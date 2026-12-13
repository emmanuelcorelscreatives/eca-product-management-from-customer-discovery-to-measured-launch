# Service-request metrics practice

Use [the workbook](service-request-metrics.xlsx) alongside the original cell map. All inputs and outputs are fictional practice figures. Recalculate in your spreadsheet app and save your own copy. The workbook contains only the supplied metric tree, case inputs, calculations and an independent check; it is not an event log or evidence of an observed return.

## Trace and change

- Check B14 = 0.42 and B15 = 580. These are based on the same hypothetical arrival cohort, not a joined request/reply/booking dataset.
- In Middle C37:C42 expect 203, 50.75, 5.075, 4.06, 324.8 and -1602.4. Fractional counts here are modeled expectations, not observed people or bookings.
- Year-one net B42:D42 should be -4817.92, -1602.4 and 5023.52. The range comes from chosen assumptions; it is not a confidence interval.
- C45 independently recomputes the *original* middle case. C46 should be zero initially. Set C28 to zero in a disposable copy: C41 becomes zero, C42 becomes -5500, and C46 becomes -3897.6 because the independent check still represents the original assumptions. Do not zero the difference by typing over a formula. Either restore C28 = 0.25 or independently justify and document a changed check.
- If there is no eligible population, B14 does not define a valid rate. Keep the error visible and explain why the denominator is missing or zero; do not silently replace it with a favorable rate.

The formulas were recalculated independently and read back from XLSX, but no Google Sheets or Excel desktop interface test or live instrumentation audit is claimed. The baseline lacks the joins and business-day detail needed for a causal claim. Preserve the distinction between a forecast assumption and a measured observation.
