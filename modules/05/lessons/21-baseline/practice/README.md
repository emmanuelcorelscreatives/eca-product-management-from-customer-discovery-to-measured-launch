# Reminder baseline — exact worked sheet

[Download the worked workbook](baseline-worked.xlsx).

Synthetic appointment example; not actual event telemetry, people counts, or the customer-request handoff case. The original worksheet remains beside this companion.

Open baseline-worked.xlsx. Practice retains the saved A1:D5, B7:B9 and A11:B18 map. Read the limitations block before interpreting the result. Copy the workbook before experimenting.

## Recalculate and challenge

1. Included Complete rows: 360 eligible appointments and 138 recorded confirmations. B9 is 138/360 = 38.3% displayed to one decimal; not the average of weekly percentages.
2. Change the incomplete row counts: neither total should move while its status is incomplete.
3. Only as a fictional completeness challenge, change D5 to Complete: totals 485 and188, share188/485 =38.8% to one decimal. Restore the status; do not infer a real feed is complete by changing a label.
4. Mark all rows incomplete: B7 becomes0 and B9 is undefined (#DIV/0!), NOT a measured zero confirmation rate. Restore before continuing.
5. Confirm each included count is a nonnegative integer with recorded confirmations no greater than eligible appointments. Original formulas do not enforce this: changing C2 to121 while B2=120 produces an invalid row, even if the overall ratio looks plausible. Reject that input and restore42. A missing count is unknown, not zero; stop and reconcile rather than silently coerce.

No IDs or event timestamps exist here: duplication, eligibility and24-hour matching cannot be audited. Complete is only a supplied export label. This is not attendance, causal impact, adoption evidence, or a forecast.
