"""New E06–E08 checks only: copy/edit variants and learner navigation."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PRACTICE = ROOT / 'practice'


def module(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


class GuidedMaterialTests(unittest.TestCase):
    def test_exact_launch_copy_edits(self):
        pack = PRACTICE / 'shift-handoff-launch'
        base = json.loads((pack / 'readiness-card.json').read_text())
        rule = module(pack / 'check_readiness.py')
        for key, expected in [('measurement_complete', 'Inconclusive'), ('backup_coverage', 'Hold readiness')]:
            with self.subTest(key=key):
                copy = dict(base, **{key: False})
                self.assertEqual([k for k in base if copy[k] != base[k]], [key])
                result = rule.assess(copy)
                self.assertEqual(result['decision'], expected)
                self.assertEqual(result['unmet_conditions'], [key])
                self.assertFalse(result['authorized_to_launch'])
                self.assertEqual(result['breaches'], [])

    def test_43_coverage_only_preserves_separate_negative_lineage(self):
        pack = PRACTICE / 'shift-handoff-launch'
        negative = json.loads((pack / 'changed-card.json').read_text())
        copy = dict(negative, false_acknowledgements=0)
        self.assertEqual([k for k in negative if negative[k] != copy[k]], ['false_acknowledgements'])
        result = module(pack / 'check_readiness.py').assess(copy)
        self.assertEqual(result['decision'], 'Hold readiness')
        self.assertEqual(result['unmet_conditions'], ['primary_coverage'])
        self.assertEqual(result['breaches'], [])
        self.assertFalse(result['authorized_to_launch'])

    def test_exact_capstone_copy_edits_and_restoration_limit(self):
        pack = PRACTICE / 'shift-handoff-capstone'
        base = json.loads((pack / 'decision-baseline.json').read_text())
        negative = json.loads((pack / 'decision-challenge.json').read_text())
        rule = module(pack / 'decide.py')
        no_comparable = dict(base, comparable_evidence_available=False)
        restored = dict(no_comparable, comparable_evidence_available=True)
        recipient_restored = dict(negative, authoritative_recipient_path_confirmed=True)
        fallback_missing = dict(recipient_restored, manual_fallback_confirmed=False)
        self.assertEqual(restored, base)  # No new evidence: only a baseline branch.
        self.assertTrue(all(recipient_restored[k] == base[k] for k in rule.FIELDS))
        for card, expected in [(no_comparable, 'Revise'), (restored, 'Proceed'),
                               (recipient_restored, 'Proceed'), (fallback_missing, 'Revise')]:
            self.assertEqual(rule.decide(card)['recommendation'], expected)
            self.assertFalse(rule.decide(card)['operational_use_authorized'])

    def test_challenge_inputs_precede_pause_check_and_answer_reveal(self):
        for number, filename, answer in [(31, 'challenge-card.json', 'challenge-answer.md'),
                                         (37, 'observations-challenge.csv', 'challenge-answer.md'),
                                         (43, 'changed-card.json', 'challenge-answer.md'),
                                         (49, 'decision-challenge.json', 'challenge-and-handover.md')]:
            with self.subTest(lesson=number):
                text = next((ROOT / 'modules').glob(f'*/lessons/{number}-*/README.md')).read_text()
                self.assertLess(text.index(filename), text.index('Prediction pause'))
                self.assertLess(text.index('Prediction pause'), text.index('optionally run'))
                self.assertLess(text.index('optionally run'), text.index('Answer reveal'))
                self.assertGreater(text.index(answer), text.index('Answer reveal'))

    def test_guided_routes_do_not_directly_reveal_next_challenge(self):
        for pack, forbidden, next_lesson, minutes in [
            ('shift-handoff-prototype', 'observations-challenge.csv', '37-', 60),
            ('shift-handoff-launch', 'changed-card.json', '43-', 60),
            ('shift-handoff-capstone', 'decision-challenge.json', '49-', 55)]:
            with self.subTest(pack=pack):
                text = (PRACTICE / pack / 'README.md').read_text()
                self.assertNotIn(f']({forbidden})', text)
                self.assertIn(next_lesson, text)
                self.assertIn(f'**{minutes} minutes', text)
        self.assertEqual(sum([10, 10, 15, 10, 10, 5]), 60)
        self.assertEqual(sum([10, 10, 15, 15, 10]), 60)
        self.assertEqual(sum([10, 10, 15, 10, 10]), 55)
