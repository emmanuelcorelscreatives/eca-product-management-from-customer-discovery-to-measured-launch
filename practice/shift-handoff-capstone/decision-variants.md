# Optional capstone decision variants — synthetic copies only

These exercises are model checks, not restored evidence or a safe operating path. Preserve the original cards. Paper users can copy fields and apply the same [rule](decide.py). For local commands, work from a writable local copy of `practice/shift-handoff-capstone`; copy with your file manager or use the POSIX commands below. If a copy name exists, choose a fresh name (`cp -n` will not overwrite it). Use real JSON booleans, not strings.

## Lesson 48: comparable evidence, before the final challenge

```sh
cp -n decision-baseline.json learner-no-comparable.SYNTHETIC.json
```

Edit only `comparable_evidence_available` from `true` to `false` in the copy. Predict and run `python3 decide.py learner-no-comparable.SYNTHETIC.json`. To repeat an explicitly hypothetical corrected-state branch:

```sh
cp -n learner-no-comparable.SYNTHETIC.json learner-comparable-restored.SYNTHETIC.json
```

In the second copy set only `comparable_evidence_available` back to `true`; run `python3 decide.py learner-comparable-restored.SYNTHETIC.json`. **Expected after prediction:** **Revise** then **Proceed**, both unauthorized for operations. The restored fields return to baseline values; the second run is not independent evidence that comparable observations were found. Keep the original negative/counterfactual and result separate.

## Lesson 49 only: recipient reversal and joint blocker

Complete the [original final challenge prediction](../../modules/09/lessons/49-challenge-and-review-capstone-product-decision/README.md) before this comparison.

```sh
cp -n decision-challenge.json learner-recipient-restored.SYNTHETIC.json
```

Set only `authoritative_recipient_path_confirmed` to `true` in the copy; predict and run `python3 decide.py learner-recipient-restored.SYNTHETIC.json`. Then:

```sh
cp -n learner-recipient-restored.SYNTHETIC.json learner-joint-fallback-missing.SYNTHETIC.json
```

In that further copy set only `manual_fallback_confirmed` to `false`; predict and run `python3 decide.py learner-joint-fallback-missing.SYNTHETIC.json`. **Expected after prediction:** **Proceed** then **Revise**, both unauthorized. The first is a return to the baseline decision conditions, not independent identity evidence; in the second, fallback still blocks progression. Retain the original challenge and its Revise result. Put your actual result and proposed follow-up in the [submission record](submission-review-record.md).
