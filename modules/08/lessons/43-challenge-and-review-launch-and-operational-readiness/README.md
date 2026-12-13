# 43. Challenge and review: Launch and operational readiness

[Course index](../../../../README.md)

## Learning objective

Apply a stop condition and correct the plan’s response to a poor outcome.

## Materials — inputs first

- [Conditional manual recovery: roles are not coverage](../../../../practice/shift-handoff-launch/manual-route-handoff.md)

1. Read the [rule/setup](../../../../practice/shift-handoff-launch/decision-models.md) and preserve the [baseline](../../../../practice/shift-handoff-launch/readiness-card.json).
2. Open the **original challenge input**: [changed-card.json](../../../../practice/shift-handoff-launch/changed-card.json). Use the [working record](../../../../practice/shift-handoff-launch/plan-template.md); do not overwrite originals.
3. **Prediction pause:** write the changed input, expected result and reason before running or revealing the answer.
4. From the corresponding local practice directory, optionally run `python3 check_readiness.py changed-card.json`. Otherwise identify your paper rule check. Record the actual result separately; this is synthetic practice, not observed participant or operating evidence.
5. **Answer reveal — only after your prediction and check:** [original worked answer](../../../../practice/shift-handoff-launch/challenge-answer.md). Keep the original result, correction and open limits attached to their own inputs.

**Optional coverage-only comparison, after the original reveal:** From a writable local copy of `practice/shift-handoff-launch`, copy `changed-card.json` to an unused `learner-primary-only.SYNTHETIC.json` (file manager or `cp -n changed-card.json learner-primary-only.SYNTHETIC.json`). In the copy set only `false_acknowledgements` from `1` to `0`; keep `primary_coverage` false. Predict, then run `python3 check_readiness.py learner-primary-only.SYNTHETIC.json`. Expected: **Hold readiness**, `primary_coverage` unmet, no breach, `authorized_to_launch=false`. Paper users can apply the same rule. This is a separate hypothetical input, not an alteration or resolution of the original negative.

## Check your understanding

Your plan includes a workable stop condition and a response when results are poor.

## Next lesson

Next, you’ll connect the customer problem and proposed scope into a single evidence narrative.
