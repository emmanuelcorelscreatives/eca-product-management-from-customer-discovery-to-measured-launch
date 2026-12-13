"""Focused E04 worked example: two different evidence models, two results."""
import csv
import importlib.util
import json
from pathlib import Path
import unittest

PACK = Path(__file__).resolve().parents[1] / 'practice'


def load(relative):
    path = PACK / relative
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CombinedGapTests(unittest.TestCase):
    def test_outcome_is_inconclusive_while_readiness_is_held(self):
        evidence = load('shift-handoff-evidence/reconcile.py')
        readiness = load('shift-handoff-launch/check_readiness.py')
        with (PACK / 'shift-handoff-evidence/handoffs.csv').open(newline='', encoding='utf-8') as stream:
            rows = list(csv.DictReader(stream))
        next(row for row in rows if row['handoff_id'] == 'H205')['record_complete'] = 'false'
        outcome = evidence.reconcile(rows, evidence.utc('2026-10-05T10:00:00Z'))
        self.assertEqual(outcome['counts']['eligible'], 5)
        self.assertEqual(outcome['counts']['missing'], 1)
        self.assertIsNone(outcome['on_time_rate'])
        self.assertEqual(outcome['status'], 'Inconclusive')
        self.assertFalse(outcome['authorized_to_launch'])

        # Independent hypothetical card inputs, not inferred from outcome fields.
        baseline = json.loads((PACK / 'shift-handoff-launch/readiness-card.json').read_text(encoding='utf-8'))
        card = dict(baseline, primary_coverage=False, measurement_complete=False)
        decision = readiness.assess(card)
        self.assertEqual(decision['decision'], 'Hold readiness')
        self.assertEqual(decision['unmet_conditions'], ['primary_coverage', 'measurement_complete'])
        self.assertFalse(decision['authorized_to_launch'])
