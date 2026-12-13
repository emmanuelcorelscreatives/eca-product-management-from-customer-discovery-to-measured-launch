"""Focused E02/E03 CSV validation and unchanged synthetic verdict checks."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PACK = Path(__file__).resolve().parents[1] / 'practice/shift-handoff-prototype'
BASE = PACK / 'observations-baseline.csv'
CHALLENGE = PACK / 'observations-challenge.csv'
FIELDS = ('records', 'incomplete', 'unassisted_successes', 'state_misunderstandings', 'outcome')


def run(path):
    return subprocess.run([sys.executable, '-B', str(PACK / 'review_observations.py'), str(path)],
                          capture_output=True, text=True)


class ObservationRecordContractTests(unittest.TestCase):
    def with_copy(self, change):
        # Use the in-repository test directory only, not a shared temp folder.
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as folder:
            with BASE.open(newline='', encoding='utf-8') as stream:
                records = list(csv.reader(stream))
            change(records)
            path = Path(folder) / 'observations.csv'
            with path.open('w', newline='', encoding='utf-8') as stream:
                csv.writer(stream).writerows(records)
            return run(path)

    def expect_verdict(self, process, expected):
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(process.stderr, '')
        result = json.loads(process.stdout)
        self.assertEqual(tuple(result[k] for k in FIELDS), expected)

    def expect_invalid(self, process, message):
        self.assertEqual(process.returncode, 2)
        self.assertEqual(process.stdout, '')
        self.assertEqual(process.stderr, f'Invalid observations: {message}\n')

    def test_truncated_note_is_clean_input_rejection(self):
        self.expect_invalid(self.with_copy(lambda rows: rows[1].pop()), 'Retain an observation note')

    def test_blank_and_whitespace_notes_are_input_rejections(self):
        for value in ('', '   '):
            with self.subTest(value=value):
                self.expect_invalid(self.with_copy(lambda rows: rows[1].__setitem__(5, value)),
                                    'Retain an observation note')

    def test_blank_flag_is_invalid_not_unknown(self):
        self.expect_invalid(self.with_copy(lambda rows: rows[-1].__setitem__(4, '')),
                            'Expected yes, no or unknown')

    def test_known_missing_explanation_preserves_five_planned_records(self):
        def change(rows):
            rows[-1][4:] = ['unknown', 'Explanation not captured in this synthetic copy.']
        self.expect_verdict(self.with_copy(change), (5, 1, 3, 0, 'Inconclusive'))

    def test_known_wrong_indication_is_not_unknown(self):
        self.expect_verdict(run(CHALLENGE), (5, 0, 3, 1, 'Revise'))

    def test_unrun_slot_is_not_dropped(self):
        def change(rows):
            rows[-1][1:] = ['unknown'] * 4 + ['Not run in this synthetic copy: setup unavailable.']
        self.expect_verdict(self.with_copy(change), (5, 1, 3, 0, 'Inconclusive'))

    def test_baseline_is_unchanged(self):
        self.expect_verdict(run(BASE), (5, 0, 4, 0, 'Candidate next validation'))
