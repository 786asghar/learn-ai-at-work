# Stage 2 report: age the open invoices

Run in `step-17-four-part-brief/work/runs/fresh/`, as of Monday 2 November 2026 (`2026-11-02`). Stage 2 only ran after the learner said to go on, past the brief's stop.

## Control totals

| | Rows | Total |
| --- | --- | --- |
| Open invoices after stage 1 | 39 | 36,382.79 |
| Not yet due | 24 | 18,028.55 |
| 1 to 30 days overdue | 10 | 11,946.45 |
| 31 to 60 days overdue | 4 | 4,993.03 |
| 61 to 90 days overdue | 1 | 1,414.76 |
| Over 90 days overdue | 0 | 0.00 |

The five bands add up to the open total: 18,028.55 + 11,946.45 + 4,993.03 + 1,414.76 + 0.00 = 36,382.79, and 24 + 10 + 4 + 1 + 0 = 39 rows.

## How the open amount was worked out

An invoice is open when its ledger amount minus what it was already paid is above zero, and then stage 1's applied amounts come off it. Every invoice stage 1 paid in full leaves this list. One is only part paid: INV-4247 (Bluebell Tea House), where Rosa approved 50.49 of 100.99, so 50.50 stays open. The four payments stage 1 could not allocate changed nothing here, because nothing was applied to an invoice.

The disputed invoice INV-4199 (Brickyard Bistro, 1,084.06, 33 days overdue) is in the list: it is still owed until a credit note is approved. Stage 3 leaves it out of the reminders, as policy 6.2 says.

## Hold triggers

One account meets a trigger (`stage-2-holds.csv`), and only the more-than-60-days one:

- **Harbourline Hotels Group (C001):** INV-4141 is 72 days overdue. Its balance, 10,211.79, is under its 25,000 limit, so the limit trigger does not apply.

No account is more than 10 percent over its credit limit. Ben proposes a hold and Rosa approves it; this run lists the account and neither places nor lifts anything (4.3).

## For the check

Compare the open total and the overdue part with your step 04 figures, or step 09's corrected ones if your corrections file settled a payment. Those files are not in this workspace, so I could not compare them myself.
