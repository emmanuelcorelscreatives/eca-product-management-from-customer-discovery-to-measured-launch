"""New bounded E01/E09–E13 document contracts, not old fixture/planner reruns."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CAP = ROOT / 'practice/shift-handoff-capstone'
PROTOTYPE = ROOT / 'practice/shift-handoff-prototype'
LAUNCH = ROOT / 'practice/shift-handoff-launch'
SCOPE = ROOT / 'practice/shift-handoff-scope'


class SourceRoleRubricContextTests(unittest.TestCase):
    def test_bridge_distinguishes_saved_criterion_from_new_requirement(self):
        text = (SCOPE / 'saved-to-practice-bridge.md').read_text()
        self.assertIn('same open request on both sides of the shift change', text)
        self.assertIn('new exercise requirement', text)
        self.assertIn('replacement for that setup only', text)
        self.assertIn('not an instruction to open an account', text)

    def test_local_prototype_contract_excludes_missing_capabilities(self):
        text = (PROTOTYPE / 'design-notes.md').read_text()
        self.assertIn('no outgoing proposal flow, recipient selector, authentication', text)
        self.assertIn('first indicated request', text)
        self.assertIn('functional check', text)
        self.assertIn('not a study or accessibility acceptance', text)
        html = (PROTOTYPE / 'prototype.html').read_text()
        self.assertIn('Proposed receiving operator: Alex', html)
        self.assertIn('type="button" disabled', html)

    def test_claim_anchors_include_raw_negative_and_correct_units(self):
        text = (CAP / 'evidence-and-brief.md').read_text()
        section = text.split('## Claim-level source anchors', 1)[1]
        self.assertIn('No relevant handoff interview source supplied', section)
        self.assertIn('observations-challenge.csv', section)
        self.assertIn('test-plan.md#operational-scoring', section)
        self.assertIn('participant-style records', section)
        self.assertIn('request + handoff', section)
        self.assertIn('neither records selections nor exports observations', (PROTOTYPE / 'observation-recording.md').read_text())
        self.assertNotIn('challenge-and-handover.md', text)
        self.assertNotIn('challenge-answer.md', text)

    def test_tradeoff_route_does_not_open_final_card_or_priority_answers(self):
        text = (CAP / 'tradeoff-worksheet.md').read_text()
        self.assertNotIn('decision-challenge.json', text)
        self.assertNotIn('| Priority |', text)
        self.assertIn('comparable evidence is unavailable', text)
        page = next(ROOT.glob('modules/09/lessons/45-*/README.md')).read_text()
        self.assertIn('tradeoff-worksheet.md', page)
        self.assertIn('options-and-assumptions.md#options-comparison', page)
        self.assertNotIn('assumption-register--lesson-46', page)

    def test_manual_handoff_does_not_infer_coverage_or_authority(self):
        text = (LAUNCH / 'manual-route-handoff.md').read_text()
        self.assertIn('not authority to restart', text)
        self.assertIn('not the receiving worker', text)
        self.assertIn('Primary unavailable plus backup named is not primary coverage', text)
        self.assertIn('hold affected progression', text)
        self.assertIn('neither a card flag nor a plausible backup name is a staffing receipt', text)

    def test_rubric_is_separate_from_guided_routes_and_score_cannot_waive_gates(self):
        text = (CAP / 'assessment-worksheet.md').read_text()
        weights = [int(v) for v in re.findall(r'^\|[^|]+\| (\d+) \|', text, re.M)]
        self.assertEqual(weights, [25, 25, 25, 15, 10])
        self.assertEqual(sum(weights), 100)
        self.assertIn('70/100 and all applicable acceptance conditions', text)
        self.assertIn('requires correction / unverified', text)
        self.assertIn('not a grade or permission', text)
        for p in [CAP / 'README.md', CAP / 'evidence-and-brief.md']:
            self.assertNotIn('assessment-worksheet.md', p.read_text())
        page = next(ROOT.glob('modules/09/lessons/49-*/README.md')).read_text()
        self.assertLess(page.index('Answer reveal'), page.index('assessment-worksheet.md'))

    def test_new_document_links_and_section_anchors_resolve(self):
        docs = [SCOPE / 'saved-to-practice-bridge.md', PROTOTYPE / 'design-notes.md',
                LAUNCH / 'manual-route-handoff.md', CAP / 'tradeoff-worksheet.md',
                CAP / 'brief-template.md', CAP / 'assessment-worksheet.md', CAP / 'evidence-and-brief.md']
        for p in docs:
            for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', p.read_text()):
                with self.subTest(file=p.name, target=target):
                    body, _, anchor = target.partition('#')
                    dest = p.parent / body
                    self.assertTrue(dest.exists())
                    if anchor:
                        headings = re.findall(r'^#+ (.+)$', dest.read_text(), re.M)
                        slugs = [re.sub(r'[^a-z0-9 -]', '', h.lower()).replace(' ', '-') for h in headings]
                        self.assertIn(anchor, slugs)
