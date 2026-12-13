# Record the first indicated request

Paper or local notes only. The examples are synthetic; they are not additional participant observations. Keep the original [baseline](observations-baseline.csv) and [challenge](observations-challenge.csv) unchanged. Use the [test plan](test-plan.md) for the neutral task and [conclusion template](conclusion-template.md) for reporting.

## Moderator sheet

Record the prototype version, task version and source status before scoring. For the **first indicated request**, note the first item unambiguously named, pointed to or acted on as an answer to the task. Record the method and sequence relative to any hint. Do not log a click that did not occur: R-102 can be named or pointed to, but its control is disabled; the prototype neither records selections nor exports observations. If a participant first indicates R-102 and later switches, retain R-102. If a hint comes first, record it, and do not treat the eventual indication as unassisted. If the first indication is ambiguous or not observed, use `unknown` rather than guessing. Distinguish **no indication observed** from a **known wrong indication** in the note.

| Planned slot | First indication, method and sequence | Acknowledged / hint / state understood | Comparable? Stop, interruption or missing reason | Behavior note and evidence status |
|---|---|---|---|---|
| P01 | | | | |
| P02 | | | | |
| P03 | | | | |
| P04 | | | | |
| P05 | | | | |

Preserve the source observations. In a separate analysis copy, map to `participant_id,first_request,acknowledged,hint,state_understood,note`. The three behavior flags use `yes`, `no`, or `unknown`; `first_request` uses `R-101`, `R-102`, or `unknown`. A required value that cannot be compared should be `unknown` with a note explaining why. For an unrun slot retain its ID, mark all four task fields `unknown`, and note why it was not run. A technical interruption or inaccessible setup is not a demonstrated misunderstanding. Do not convert `unknown` to `no` or assume zero failures.

## Worked cases

| Fictional recording | Coding and reason |
|---|---|
| First names R-102 before any hint, never acknowledges, explains pending as confirmed | `R-102,no,no,no`; the indication is known even though no R-102 click was possible. This illustrates the challenge's coded values, not its exact undocumented gesture. |
| Moderator directs attention to the pending item, then the person indicates R-101, acknowledges and explains correctly | `R-101,yes,yes,yes`; a known assisted completion, not an unassisted success. |
| Screen freezes before any identifiable indication; task is stopped | First request `unknown`; mark other unobserved required values `unknown` and record the interruption. Keep the slot in the planned five. |
| Baseline copy, only P05's explanation was not captured | Change only `state_understood` to `unknown` and update the copy's note. Three known unassisted successes, one incomplete of five, **Inconclusive**; not a rate over four. |
| CSV row ends before its note column, or a behavior flag is blank | **Invalid input**; no evidence verdict. Reconcile against the source, do not invent a note or flag. A valid `unknown` with a reason is different. |

Optional local check: run `python3 review_observations.py observations-baseline.csv` from this directory, then use `observations-challenge.csv` or your separate copy. Expected unchanged baseline: **4/5, Candidate next validation**; challenge: **3/5, one misunderstanding, Revise**. Separately record what you actually ran or calculated. The checker can validate field values and apply the classroom rule, but it cannot independently verify a note, assess comparability, or observe a person.
