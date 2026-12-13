# Correct the handoff estimate and measurement claim

Use [the review workbook](handoff-review.xlsx), or paste [the clean starter grid](handoff-review-starter.tsv) into a blank sheet at A1. The Starter tab preserves the flawed starting record; try the correction before reading Solution. Expected results are not observations from a real product.

1. Keep B3 = 1000 and the original B8/B9 results 40/120 unchanged. Put the audited eligible count **600** in C3.
2. Calculate C8 `=C3*C4*C6` and C9 `=C3*C5*C7`: expect **24 and 72** additional completing accounts as conditional 30-day scenarios, not achieved improvement.
3. Calculate C13 `=C11-C12` and C14 `=C12/C11`: expect **4 unmatched confirmed accounts** and **8/12**, about **66.7%**, matching the checked confirmed-completion sample. Dividing by all 20 eligible sample accounts answers a different question.
4. Qualify the claim: the event undercounts confirmed completions in this check and is not yet a reliable 30-day success measure. Do not apply the one-week sample match fraction to the full 30-day population as a correction factor.
5. Record the open check: reconcile unmatched accounts, verify event capture for the eligible cohort and compare with independently confirmed completions over a complete 30-day window.

Retain both the original and revised statements, changed input, live formulas and unresolved measurement limitation. The workbook’s values were formula-engine checked and read back from XLSX; a live event audit or spreadsheet-app interface validation has not been performed.
