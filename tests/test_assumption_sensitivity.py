"""Checks the newly authored exercise, not saved narration or real evidence."""
import importlib.util
import itertools
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / 'practice/shift-handoff-capstone'


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, PACK / filename)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


rule = module('decision_rule', 'decide.py')
sensitivity = module('sensitivity', 'assumption-sensitivity.py')


class SensitivityTests(unittest.TestCase):
    def setUp(self):
        self.card = json.loads((PACK / 'decision-baseline.json').read_text())

    def test_baseline_worked_results_and_no_mutation(self):
        original = dict(self.card)
        report = sensitivity.compare(self.card, rule.decide)
        self.assertEqual(self.card, original)
        self.assertEqual(report['baseline_recommendation'], 'Proceed')
        self.assertEqual([r['recommendation'] for r in report['comparisons']],
                         ['Stop', 'Revise', 'Revise', 'Revise', 'Revise'])
        self.assertTrue(all(r['recommendation_changes'] for r in report['comparisons']))
        self.assertFalse(report['operational_use_authorized'])

    def test_challenge_worked_results_and_masked_reasons(self):
        card = json.loads((PACK / 'decision-challenge.json').read_text())
        report = sensitivity.compare(card, rule.decide)
        self.assertEqual(report['baseline_recommendation'], 'Revise')
        self.assertEqual([r['recommendation'] for r in report['comparisons']],
                         ['Stop', 'Proceed', 'Revise', 'Revise', 'Revise'])
        self.assertEqual([r['recommendation_changes'] for r in report['comparisons']],
                         [True, True, False, False, False])
        self.assertIn('Pause and contain', report['comparisons'][3]['reason'])
        self.assertIn('inconclusive', rule.decide(dict(self.card, comparable_evidence_available=False))['reason'])

    def test_joint_blockers_and_breach_precedence(self):
        both = dict(self.card, authoritative_recipient_path_confirmed=False, manual_fallback_confirmed=False)
        self.assertEqual(rule.decide(both)['recommendation'], 'Revise')
        both['authoritative_recipient_path_confirmed'] = True
        self.assertEqual(rule.decide(both)['recommendation'], 'Revise')
        both['manual_fallback_confirmed'] = True
        self.assertEqual(rule.decide(both)['recommendation'], 'Proceed')
        self.assertIn('Pause and contain', rule.decide(dict(self.card, safe_validation_available=False,
                                                          open_ownership_breach=True))['reason'])

    def test_every_boolean_card_has_five_isolated_comparisons(self):
        for flags in itertools.product([False, True], repeat=5):
            card = dict(scenario='Synthetic', **dict(zip(rule.FIELDS, flags)))
            original = dict(card)
            report = sensitivity.compare(card, rule.decide)
            self.assertEqual(card, original)
            self.assertEqual(len(report['comparisons']), 5)
            for row in report['comparisons']:
                self.assertIs(row['original'], card[row['field']])
                self.assertIs(row['changed'], not card[row['field']])
                changed = dict(card, **{row['field']: row['changed']})
                self.assertEqual(row['recommendation'], rule.decide(changed)['recommendation'])
                self.assertFalse(row['operational_use_authorized'])

    def test_unknown_is_not_false(self):
        for invalid in [None, 'unknown', 0]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                sensitivity.compare(dict(self.card, manual_fallback_confirmed=invalid), rule.decide)
