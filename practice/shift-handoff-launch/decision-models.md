# Two models: outcome evidence is not overall readiness

These are separate **synthetic teaching models**, not a live operating policy. Preserve uncertainty and record both results. No script result authorizes launch. Prototype participant records are a third, separate task-analysis case—not either operational population here.

| Model / exact source | Inputs and scope | Precedence / expected label |
|---|---|---|
| Offer/outcome reconciliation: [`reconcile.py`](../shift-handoff-evidence/reconcile.py), [contract and fixture](../shift-handoff-evidence/README.md) | Distinct eligible offer keyed by request + handoff, inclusive deadline and independent fictional owner records. No staffing or implementation-readiness inputs. | Invalid schema/join/order or cutoff before a deadline: **input rejection**, no verdict. Otherwise any confirmed guardrail: **Pause and contain** (even with missing records). Otherwise missing/disputed/no eligible records: **Inconclusive**, null rate. Otherwise **Review complete fixture** and a rate, never a readiness approval. |
| Overall readiness: [`check_readiness.py`](check_readiness.py), [original baseline](readiness-card.json) and [negative](changed-card.json) | Explicit synthetic prerequisite, primary/backup coverage, manual-route and measurement booleans plus confirmed guardrail counts. | Invalid schema/types/counts: **input rejection**. Otherwise breach: **Pause and contain**. Otherwise missing prerequisite/coverage/manual route: **Hold readiness**. Otherwise measurement incomplete: **Inconclusive**. Otherwise **Eligible for a bounded decision**, authorization still false. |

**Do not auto-populate either model from the other's output.** A complete fixture calculation does not prove a source is trustworthy, primary support is available or measurement is complete. A row-level `Inconclusive` cannot overrule an operating-readiness hold. A positive breach must not be suppressed because coverage is also absent. If an actual count or condition is unknown, reconcile it outside the checker; do not turn unknown into zero, guessed booleans or a manufactured incident.

## Recording worksheet

| Case / input version / stage | Expected outcome-evidence result and reason | Actual local/manual result | Readiness conditions and expected result | Actual local/manual result | Source-review gap / proposed role / permission needed |
|---|---|---|---|---|---|
| | | | | | |

Keep expected, actual-local, synthetic supplied and proposed statuses separate. An input error is not a failed participant or operational outcome. A manual judgment must say which evidence/condition supports it.

## Worked combined case

In a **separate copy** of [`handoffs.csv`](../shift-handoff-evidence/handoffs.csv), mark H205 `record_complete=false`; retain the five eligible offers. Outcome evidence is **Inconclusive**, missing=1, rate=null. Independently suppose a readiness scenario has measurement incomplete **and primary coverage absent**, other prerequisites true and no confirmed breach. Readiness is **Hold readiness**, with both primary and measurement listed as unmet. The row evidence is inconclusive and the overall readiness is held—these are not contradictory.

For a local rehearsal from the repository root, after saving the CSV copy in your own working folder:

```sh
python3 practice/shift-handoff-evidence/reconcile.py /path/to/your-copy.csv --observed-through 2026-10-05T10:00:00Z
```

For readiness, make your own copy of `readiness-card.json`, change exactly `measurement_complete` and `primary_coverage` to JSON `false`, leave guardrail counts zero, and run:

```sh
python3 practice/shift-handoff-launch/check_readiness.py /path/to/your-card-copy.json
```

The paths above are placeholders, not supplied downloads. Compare your actual output with the expectations before interpreting. Preserve the original cards and negative. If you change only measurement to false, expect **Inconclusive**; if you then introduce a confirmed breach in a distinct synthetic copy, expect **Pause and contain**, not Hold. Never invent a real breach just to fill a field.

The original complete row fixture gives **2/5 = 40%**, not a minimum success condition, measured improvement or launch gate. See [stage-specific evidence](stage-metrics.md) for why this does not measure a shadow pilot's operational transfers.
