# Opportunity estimate — exact worked sheet

[Download the worked workbook](opportunity-worked.xlsx).

Standalone synthetic appointment-rescheduling case, not observed results or the later handoff product forecast. Every numeric input is an assumption. Open opportunity-worked.xlsx; the original row/column map is retained.

## Recalculate and challenge

- B5/C5:30/140 completed requests per week. B6/C6:90/840 net minutes per week. B7/C7:1.5/14 net hours per week. Hours are not automatically cash savings or released staffing capacity.
- Sensitivity holds300 requests and4 minutes constant:3/7 hours, difference4. It is not the same as the1.5–14 range, where several assumptions vary together.
- Change C3 to25%: C7=10, C15=2. Restore35%.
- Change C4 to0: high-case hours become0; the separate sensitivity still holds4 minutes in row11, so C15 remains4. Restore6.
- Input review: requests must be nonnegative counts within the stated400/week planning limit; shares in[0,1]; net minutes nonnegative for this model. A share of120% calculates480 completions but is invalid, not a better opportunity. Formulas intentionally reproduce the original and are not validators. Blank/unknown inputs are not zero; withhold the conclusion until defined.
- Preserve units, denominator, weekly period and scenario labels. Review low/high ordering after edits; these are conditional scenarios, not confidence limits, measured adoption or guaranteed demand.

Formula checks use an isolated spreadsheet engine and XLSX readback, not actual desktop Excel or live source auditing.
