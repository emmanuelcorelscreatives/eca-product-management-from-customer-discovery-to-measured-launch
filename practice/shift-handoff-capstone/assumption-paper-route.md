# Lesson 46 paper route — baseline sensitivity without the final reviewer case

New synthetic practice. Use only [decision-baseline.json](decision-baseline.json) and the [fixed decision rule](decide.py). No runtime, customer study, operational action, new evidence or permission is implied. Keep the original final reviewer card and its solution closed for lesson 49. If already exposed, label the later challenge **review/transfer**, not an unseen assessment.

This route replaces **step 4 and the second command** in the original sensitivity exercise for lesson 46. Do not follow that step or command, or open its reviewer-change solution. Its original text remains preserved; it is not required for this route. No local file copies or command execution are needed: make the following **student-created paper rows** from the baseline values.

## Blank work first — 25 additional minutes total

1. **5 minutes:** record the bounded reversible-validation decision and baseline values. Mark support synthetic/unverified, not independently confirmed.
2. **8 minutes:** make five independent baseline paper copies; flip exactly one of `safe_validation_available`, `authoritative_recipient_path_confirmed`, `manual_fallback_confirmed`, `open_ownership_breach`, or `comparable_evidence_available`. Do not accumulate changes. Predict recommendation and reason before applying the rule.
3. **7 minutes:** complete the register with consequence, proposed check and proposed role. Do not invent probabilities, accepted assignments or completed evidence.
4. **5 minutes:** build the separate A/B/C/D paper rows below. Predict each label **and reason**, then apply the rule. This is the replacement for the original reviewer's case, not that original case under a new name.

| Independent baseline flip | Source/support | Predicted recommendation/reason | Paper check/reason | Proposed next check/role and limit |
|---|---|---|---|---|
| Safe route | | | | |
| Recipient path | | | | |
| Manual fallback | | | | |
| Open breach | | | | |
| Comparable evidence | | | | |

## A/B/C/D input construction — still no solution

Start each named row from the stated parent, not whichever row you wrote last. All unnamed fields retain their parent's values.

- **A:** baseline copy; set only `manual_fallback_confirmed=false`.
- **B:** copy **A**; set only `comparable_evidence_available=false`.
- **C:** copy **B**; set only `open_ownership_breach=true`.
- **D:** copy **B, not C**; restore only `manual_fallback_confirmed=true`. Comparable evidence stays false and breach stays false.

| Paper row / parent | Exact values changed and remaining blockers | Prediction/reason before rule check | Actual labelled paper check/reason, or not run | Next evidence/role, unverified |
|---|---|---|---|---|
| A / baseline | | | | |
| B / A | | | | |
| C / B | | | | |
| D / B, NOT C | | | | |

**Pause:** finish your own values, predictions and paper checks before the reveal below. Retain disagreements rather than erasing them. If reading raw Markdown reveals the solution early, mark prior exposure honestly.

<details>
<summary>Worked paper solution — open only after predictions and rule checks</summary>

Baseline can yield **Proceed** for reversible validation only. The five isolated flips yield **Stop** for safe-route false, then **Revise** for each other flip. Reasons differ: recipient/recovery dependency, containment, or inconclusive evidence. A safety concern is not less important just because its label is Revise rather than Stop. Rank by the bounded decision and actual support, not by ease of testing or invented probabilities.

- **A:** **Revise**, ownership/recovery dependency; fallback is false.
- **B:** **Revise**, dependency still controls because fallback remains false; comparable evidence is also unavailable.
- **C:** **Revise**, **containment** reason takes precedence because breach is true. Keep both other blockers.
- **D:** **Revise**, **inconclusive evidence** reason: fallback restored, no breach, comparable evidence still false. It is copied from B, not C.

All rows retain `operational_use_authorized=false`. The same recommendation can mask a different reason; one-change sensitivity does not establish independence. These are paper rule calculations, not a repaired fallback, an actual breach or recovered observations. Preserve original negative inputs and name actual checks separately from expectations and future proposals.

</details>
