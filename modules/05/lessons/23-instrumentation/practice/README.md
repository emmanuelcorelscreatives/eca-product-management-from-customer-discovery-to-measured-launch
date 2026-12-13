# Practice: measure first-offer adoption and confirmed seats

New **synthetic** fixture for the original community-class waitlist worksheet. It is not a real event export and has no names, emails, account details or personal data. This case is independent of the later shift handoff project.

Use Python 3.10+ and the standard library. In a terminal opened in this directory, run:

```sh
python3 measure_waitlist.py events.csv --start 2026-10-05T00:00:00Z --end 2026-10-12T00:00:00Z --observed-through 2026-10-12T23:00:00Z
```

Before running, sketch a table with one row per eligible account. Mark its first available offer and the action and confirmed-seat events that match **both** account and offer. For this exercise the cohort week and each 24-hour follow-up window are half-open UTC intervals: the start is included and the end excluded. Confirmations at or beyond expiry are treated as contradictions to reconcile. The supplied *synthetic fixture* stands in for available event history through the stated cutoff. In a real system, the time argument alone does not prove delivery, completeness, first-ever history, authentic waitlist attribution, or correct clock ordering.

## Worked result

| Account | In cohort? | Adoption? | Value? | Why |
|---|---|---|---|---|
| A01 | Yes | Yes | Yes | Matching first offer; retry and exact duplicate do not add accounts |
| A02 | Yes | Yes | No | Rejected first claim; later second-offer confirmation does not count |
| A03 | Yes | No | No | Claim is exactly at hour 24 and confirmation later; excluded by this declared endpoint |
| A04 | Yes | No | No | Open is not a claim; an apparent seat event pairs the wrong account and offer |
| A05 | No | — | — | First offer preceded the cohort even though a later offer is inside it |

Expected denominator **4**, adoption **2/4 = 50%**, confirmed seat **1/4 = 25%**, one duplicate row ignored and five noncohort/out-of-window actions ignored. These percentages describe only the known fixture, not choice, satisfaction, attendance, or a causal intervention effect.

## Challenge

1. Copy `events.csv`. Add an in-window `claim_requested` for A04/O4 with a unique event ID. Adoption becomes 3/4; value stays 1/4.
2. Lower the observation cutoff to `2026-10-12T12:00:00Z`. A04 does not have a full follow-up window. Both rates are **not derivable**, not zero; the cohort is not silently shrunk.
3. Change the repeated E03 row's account or timestamp without changing its ID. Expect a conflicting-row error, not another counted adopter.
4. Compare the worksheet’s event inventory with production needs. Which team owns booking attribution? What should happen if `offer_id` is not actually present in booking records? Then the intended value measure is not derivable—do not substitute all bookings. This numerical drill intentionally leaves out rejection reason categories and does not validate the entire event contract.
