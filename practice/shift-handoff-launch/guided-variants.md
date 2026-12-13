# Lesson 42 optional local variants — synthetic only

First predict the baseline and record your own check. These copies exercise the rule; they do not supply coverage, compare real shifts or authorize entry. Do not edit the [original card](readiness-card.json) or open the original deterioration challenge as part of this guided exercise.

From `practice/shift-handoff-launch`, make two unused filenames in your own working folder by copying the original in your file manager. The terminal equivalent below works in a POSIX shell **from a writable local copy of this folder**; `cp -n` does not overwrite existing copies. If either filename already exists, choose a fresh name and use it below.

```sh
cp -n readiness-card.json learner-measurement-only.SYNTHETIC.json
cp -n readiness-card.json learner-backup-only.SYNTHETIC.json
```

In the first copy set exactly `"measurement_complete": false` instead of `true`; in the second set only `"backup_coverage": false`. Leave all counts and other condition values intact. Save and run:

```sh
python3 check_readiness.py learner-measurement-only.SYNTHETIC.json
python3 check_readiness.py learner-backup-only.SYNTHETIC.json
```

Pause before checking: predict the label and unmet list on each. **Expected after the prediction:** first **Inconclusive**, unmet `measurement_complete`; second **Hold readiness**, unmet `backup_coverage`. Both have no breaches and `authorized_to_launch=false`. Record your actual check separately. Paper: copy the values into two rows and apply the [same precedence](decision-models.md).
