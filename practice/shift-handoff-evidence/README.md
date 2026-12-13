# Discovery-to-launch evidence bridge

New synthetic practice for the handoff case, not recovered research or a live pilot. No account, network, participant contact or service is required. The baseline uses different IDs from the prototype: do not join its rows to prototype observations or infer that the UI produced an export.

1. Complete the [proposed discovery plan](discovery-plan.md) desk review. Relevant interviews remain absent.
2. Before looking at the worked result below, classify each row of `handoffs.csv` using the contract here.
3. With Python 3.10+ and its standard library, from this folder run:

```sh
python3 reconcile.py handoffs.csv --observed-through 2026-10-05T10:00:00Z
```

Or use a table/calculator; coding is optional. From the repository root, `python3 -B -m unittest discover -s tests -v` runs the local evidence/decision regression checks without any live access.

See the [two-model decision table](../shift-handoff-launch/decision-models.md) and [stage-specific source map](../shift-handoff-launch/stage-metrics.md): these invented offer/owner rows are not shadow results or an overall readiness decision.

## Prespecified fixture contract

Each row is one independently reconciled eligible offer, joined on **request ID and handoff ID**. This assumption must be audited in real use; a CSV cannot prove eligibility, missing offers, identity, authorization or owner-state completeness. Duplicate keys are errors, never silently dropped. Recipient IDs are fictional role labels.

All timestamps use UTC. Observe all rows through the cutoff, after every deadline. Here “by the deadline” is **inclusive**, unlike the separate waitlist exercise's half-open 24-hour follow-up rule. Acknowledgement must be at/after offer and at/before cutoff. No extrapolation across cases is justified.

`record_complete` means the independently checked outcome/owner records are available. `confirmed_owner_count` is 0, 1, or 2 (2 means at least two); `confirmed_owner` names one of them when nonzero. These fields describe ownership confirmed by the handoff mechanism, not a separate manual assignment. Even a well-formed record is only a fictional assertion here. Confirmed mismatches/duplicate owners are safety signals; missing records are uncertainty, not success. An acknowledgement from the wrong recipient, or an acknowledgement with a complete owner record showing zero owners, is a false acknowledgement in this fixture. Zero recorded owners on an incomplete row is not proof of false acknowledgement. A recorded owner different from the intended recipient signals an unauthorized change under this fiction's single-recipient policy. Guardrail counts can overlap and are not additive incident totals.

Partition each offer once, in this order: missing; disputed; manual fallback; valid on-time acknowledgement; valid late acknowledgement; unacknowledged. A positive owner state without an acknowledgement is disputed, not assumed successful. Any confirmed guardrail breach overrides missing data with **Pause and contain**. Otherwise missing/disputed/no eligible rows mean **Inconclusive**. Only complete, undisputed rows yield an on-time rate. There is no effectiveness threshold or automatic go decision.

## Worked baseline

| Handoff | Classification | Reason |
|---|---|---|
| H201 | On time | Intended recipient and owner match before deadline |
| H202 | On time | Exact deadline included by this contract |
| H203 | Late | Matching acknowledgement ten minutes after deadline |
| H204 | Manual | Recorded manual route, no automatic acknowledgement |
| H205 | Unacknowledged | Complete record verifies no acknowledgement |

Expected: **5 eligible, 2 on time, 1 late, 1 manual, 1 unacknowledged**, zero missing/disputed and all guardrails zero. Rate **2/5 = 40%**, status **Review complete fixture**, `authorized_to_launch: false`. This is not a measured improvement, customer satisfaction result or actual readiness.

## Challenges — preserve the baseline

Use a copy or run the tests; do not rewrite the original fixture.

- Mark H205 `record_complete=false`: denominator stays 5, missing becomes 1, rate becomes null, status **Inconclusive**. Never report 2/4.
- Also change H201 `ack_recipient` to `OTHER`: a confirmed false acknowledgement requires **Pause and contain**, despite the missing row. Keep evidence, propose manual recovery and a separate authorized review; do not perform live containment in this exercise.
- Set H202's acknowledgement one second after deadline: on time becomes 1, late 2, rate **20%**.
- Repeat H201 unchanged: reject the duplicate join rather than count extra success.
- Set the cutoff earlier than a deadline: reject the incomplete window, not a zero-rate outcome.

Attach your observed command output and input version to the [launch plan](../shift-handoff-launch/plan-template.md). The [readiness cards](../shift-handoff-launch/README.md) check different prerequisites; do not set their hypothetical booleans to true because this CSV ran. Full source validation, permissions, support coverage, implementation, accessibility and actual research are still unverified.
