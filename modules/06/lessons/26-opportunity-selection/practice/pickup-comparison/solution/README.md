# Worked comparison — reveal after prediction

These are calculated expectations from fictional supplied inputs, not observed improvements. The E column is C × D; the G column is E ÷ F. Keep fractional expectations without rounding intermediate cells.

| Row | E formula | Expected weekly updates | G formula | Expected updates per team-week |
|---|---|---:|---|---:|
| 2: handoff | `=C2*D2` | 11 | `=E2/F2` | 2.75 |
| 3: buried messages | `=C3*D3` | 10.5 | `=E3/F3` | 5.25 |
| 4: pickup changes | `=C4*D4` | 7 | `=E4/F4` | 1.4 |

Under the stated assumptions, choose buried messages for further investigation: nearly the handoff total benefit with half the rough effort. Give up 0.5 modeled weekly updates compared with handoff, in return for the higher modeled ratio. Message habits remain an assumption to examine; supplier dependency is less within the team's influence. A ratio does not override missing access, safety or a hard constraint.

**D3-only change:** 15 × 0.35 = **5.25** expected weekly updates; divide by 2 to get **2.625** per team-week. Handoff remains 11 and 2.75; pickup changes remains 7 and 1.4. The ratio ranking becomes handoff, buried messages, pickup changes. This demonstrates sensitivity, not evidence that 35% is correct or permission to release. Restoring D3 = 0.70 returns 10.5 and 5.25 for buried messages. If your unchanged rows moved, inspect their row references before explaining the ranking.

Keep your prediction beside your arithmetic check and decision revision. Actual observed results remain uncollected; do not fill that blank with these expectations. If effort is unavailable or incompatible, withhold the ratio and compare qualitatively. Use source-linked inputs for a real project rather than transporting these assumptions to the handoff practice.
