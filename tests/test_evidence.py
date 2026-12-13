"""Offline expected-result checks; no live accounts, packages or services."""
import copy
import csv
import importlib.util
import itertools
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(relative):
    spec = importlib.util.spec_from_file_location(Path(relative).stem, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


review = load('practice/shift-handoff-evidence/reconcile.py')
launch = load('practice/shift-handoff-launch/check_readiness.py')
capstone = load('practice/shift-handoff-capstone/decide.py')


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        with (ROOT / 'practice/shift-handoff-evidence/handoffs.csv').open(newline='') as f:
            self.rows = list(csv.DictReader(f))
        self.cutoff = review.utc('2026-10-05T10:00:00Z')

    def result(self):
        return review.reconcile(self.rows, self.cutoff)

    def test_baseline_partition_and_rate(self):
        r = self.result()
        self.assertEqual(r['counts'], dict(eligible=5, on_time=2, late=1, manual=1,
                                          unacknowledged=1, missing=0, disputed=0))
        self.assertEqual(r['on_time_rate'], .4)
        self.assertEqual(r['status'], 'Review complete fixture')
        self.assertFalse(r['authorized_to_launch'])
        self.assertEqual(sum(r['guardrails'].values()), 0)

    def test_order_independent(self):
        expected = self.result()
        self.rows.reverse()
        self.assertEqual(self.result(), expected)

    def test_inclusive_deadline_then_one_second_late(self):
        self.rows[1]['acknowledged_at'] = '2026-10-05T09:00:01Z'
        r = self.result()
        self.assertEqual(r['counts']['on_time'], 1)
        self.assertEqual(r['counts']['late'], 2)
        self.assertEqual(r['on_time_rate'], .2)

    def test_missing_keeps_denominator(self):
        self.rows[-1]['record_complete'] = 'false'
        r = self.result()
        self.assertEqual(r['counts']['eligible'], 5)
        self.assertEqual(r['counts']['missing'], 1)
        self.assertIsNone(r['on_time_rate'])
        self.assertEqual(r['status'], 'Inconclusive')

    def test_breach_overrides_missing(self):
        self.rows[-1]['record_complete'] = 'false'
        self.rows[0]['ack_recipient'] = 'OTHER'
        r = self.result()
        self.assertEqual(r['status'], 'Pause and contain')
        self.assertEqual(r['guardrails']['false_acknowledgements'], 1)
        self.assertEqual(r['counts']['disputed'], 1)
        self.assertIsNone(r['on_time_rate'])

    def test_missing_owner_is_not_confirmed_false_ack(self):
        self.rows[0].update(confirmed_owner='', confirmed_owner_count='0', record_complete='false')
        self.assertEqual(self.result()['status'], 'Inconclusive')
        self.assertEqual(self.result()['guardrails']['false_acknowledgements'], 0)
        self.rows[0]['record_complete'] = 'true'
        self.assertEqual(self.result()['status'], 'Pause and contain')
        self.assertEqual(self.result()['guardrails']['false_acknowledgements'], 1)

    def test_duplicate_owner(self):
        self.rows[0]['confirmed_owner_count'] = '2'
        self.assertEqual(self.result()['guardrails']['duplicate_confirmed_owners'], 1)
        self.assertEqual(self.result()['status'], 'Pause and contain')

    def test_unauthorized_owner(self):
        self.rows[0]['confirmed_owner'] = 'OTHER'
        self.assertEqual(self.result()['guardrails']['unauthorized_owner_changes'], 1)

    def test_owner_without_ack_is_disputed(self):
        self.rows[0]['acknowledged_at'] = ''
        self.rows[0]['ack_recipient'] = ''
        self.assertEqual(self.result()['counts']['disputed'], 1)
        self.assertEqual(self.result()['status'], 'Inconclusive')

    def test_no_eligible_is_not_zero_success(self):
        self.rows = []
        self.assertIsNone(self.result()['on_time_rate'])
        self.assertEqual(self.result()['status'], 'Inconclusive')

    def test_duplicate_join_rejected(self):
        self.rows.append(copy.deepcopy(self.rows[0]))
        with self.assertRaisesRegex(ValueError, 'duplicate handoff'):
            self.result()

    def test_same_request_different_handoff_not_deduplicated(self):
        row = copy.deepcopy(self.rows[0])
        row['handoff_id'] = 'H206'
        self.rows.append(row)
        self.assertEqual(self.result()['counts']['eligible'], 6)

    def test_incomplete_observation_rejected(self):
        self.cutoff = review.utc('2026-10-05T08:45:00Z')
        with self.assertRaisesRegex(ValueError, 'observation window'):
            self.result()

    def test_bad_inputs_rejected(self):
        for key, value in [('record_complete', 'yes'), ('manual_fallback', ''),
                           ('confirmed_owner_count', '-1'), ('request_id', ''),
                           ('acknowledged_at', '2026-10-05T07:00:00Z'),
                           ('acknowledged_at', '2026-10-05T08:00:00'),
                           ('confirmed_owner', ''), ('ack_recipient', '')]:
            with self.subTest(key=key, value=value):
                rows = copy.deepcopy(self.rows)
                rows[0][key] = value
                with self.assertRaises(ValueError):
                    review.reconcile(rows, self.cutoff)

    def test_schema_rejected(self):
        del self.rows[0]['manual_fallback']
        with self.assertRaises(ValueError):
            self.result()


class DecisionTests(unittest.TestCase):
    def test_all_launch_boolean_combinations_and_guardrails(self):
        base = json.loads((ROOT / 'practice/shift-handoff-launch/readiness-card.json').read_text())
        for flags in itertools.product([False, True], repeat=len(launch.BOOLS)):
            for breach in [None, *launch.COUNTS]:
                card = dict(base, **dict(zip(launch.BOOLS, flags)))
                if breach:
                    card[breach] = 1
                r = launch.assess(card)
                expected = ('Pause and contain' if breach else
                            'Hold readiness' if not all(card[k] for k in launch.BOOLS if k != 'measurement_complete') else
                            'Inconclusive' if not card['measurement_complete'] else
                            'Eligible for a bounded decision')
                with self.subTest(flags=flags, breach=breach):
                    self.assertEqual(r['decision'], expected)
                    self.assertFalse(r['authorized_to_launch'])

    def test_all_capstone_combinations(self):
        for flags in itertools.product([False, True], repeat=len(capstone.FIELDS)):
            card = dict(scenario='Synthetic branch check', **dict(zip(capstone.FIELDS, flags)))
            r = capstone.decide(card)
            expected = ('Revise' if card['open_ownership_breach'] else
                        'Stop' if not card['safe_validation_available'] else
                        'Revise' if not all(card[k] for k in capstone.FIELDS if k != 'open_ownership_breach') else 'Proceed')
            with self.subTest(flags=flags):
                self.assertEqual(r['recommendation'], expected)
                self.assertFalse(r['operational_use_authorized'])

    def test_launch_malformed_cards(self):
        base = json.loads((ROOT / 'practice/shift-handoff-launch/readiness-card.json').read_text())
        for key, value in [('primary_coverage', 'true'), ('measurement_complete', 1),
                           ('false_acknowledgements', True), ('duplicate_confirmed_owners', -1),
                           ('scenario', ' ')]:
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    launch.assess(dict(base, **{key: value}))
        with self.assertRaises(ValueError):
            launch.assess(dict(base, unknown=True))
