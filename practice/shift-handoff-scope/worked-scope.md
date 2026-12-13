# Worked scope: one handoff, one intended recipient

**Decision:** investigate whether an explicit acknowledgement state reduces responsibility ambiguity for an operator receiving an open request at shift change. This is a fictional learning decision, not a release authorization.

**Included journey:** an outgoing operator identifies an eligible open request and proposed receiving operator; the intended receiver can inspect the pending handoff and acknowledge it; involved staff can distinguish pending from confirmed ownership. A person other than the intended recipient must not appear to accept the handoff. An already acknowledged request must not appear open for a second confirmed owner.

**Minimum meaningful outcome:** the intended recipient acknowledges and correctly understands the ownership state. A button click alone is insufficient. Production use additionally requires real identity, authorization, persisted state and a usable fallback; the offline prototype does not implement these.

**Dependencies:** identifiable authorized recipient (S5), verified request eligibility, clear responsibility for unresolved work, confirmed manual fallback (S4), and a way to observe the outcome. Baseline availability in the scenario card is an assumption to challenge, not an integration test.

**Exclusions:** reminders (not needed to inspect one handoff); recurring schedules (one shift only); bulk assignment (one request only); dashboards (not needed for the individual state distinction); automatic confirmation (would remove the intended acknowledgement step). A real release cannot omit necessary authorization or recovery simply because the prototype excludes infrastructure.

| Sequence | Outcome | Prerequisite | If not supported |
|---|---|---|---|
| Now | Establish a traceable problem and intended recipient | Relevant research or explicitly provisional scenario, request/role boundaries | Revisit audience or manual alternative |
| Next | Examine state comprehension in a prototype | Hypothesis, representation, prespecified task and ethical research plan | Revise representation or question |
| If supported | Verify controlled end-to-end handoff | Authorized implementation, persistence, negative cases and recovery | Do not operationalize the prototype |
| Only after readiness decision | Consider bounded shadow/limited release | Measurement, coverage and explicit authority | Hold; no calendar-driven expansion |

The [prototype pack](../shift-handoff-prototype/README.md) addresses a narrow comprehension question. The [launch pack](../shift-handoff-launch/README.md) lists later prerequisites. Neither retroactively supplies actual discovery evidence.
