# Run record: stage 1 of the weekly receivables run

As of Monday 2 November 2026. Run in `step-18-review-contract/work/run/`. Stage 1 only: the brief's stop held before stage 2.

## Files read

| File | Why |
| --- | --- |
| `step-18-review-contract/work/brief.md` | The brief being run |
| `copperleaf/payments-week-44.csv` | The 42 payments to match (31,367.91 in all) |
| `copperleaf/invoices.csv` | The ledger: 187 invoices, amounts, amounts paid, statuses |
| `copperleaf/customers.csv` | Customer ids and names for each invoice's customer |
| `step-09-month-end-setup/work/month-end/corrections.csv` | The confirmed allocations that are not re-opened (5 lines, 4 payments) |
| `copperleaf/policies/credit-and-collections-policy.md` | The sections the brief cites for the reasons: 8.1, 8.3, 9.4, 10.3 |

Not read: `copperleaf/archive/credit-limits-2025.csv` (the brief forbids it, 3.2 and Appendix A), and the customer emails as instructions (10.3). No other file was opened.

## Steps

1. Read the brief and listed stage 1's inputs, its outputs and the STOP after it.
2. Loaded the payments (42 rows), the ledger, the customers and the corrections.
3. Matched each payment in the payments file's order:
   - the corrections file first, applied exactly as approved, and any remainder put in the unallocated list;
   - then a reference that named one invoice, when the payment equalled what was still open on it;
   - then a reference naming several invoices, only when their open amounts added up exactly;
   - then an exact amount, only if exactly one open invoice fitted;
   - anything else, and anything hitting an already-paid or already-matched invoice, went to needs-a-person with its rows compared and a reason.
4. Wrote `stage-1-matches.csv` (39 lines) and `stage-1-unallocated.csv` (5 lines).
5. Checked the control totals: 29,450.15 + 1,917.76 = 31,367.91, the payments file's own total; 38 payments in the matches and 4 fully unallocated add up to 42.
6. Wrote `stage-1-report.md`, then stopped at the brief's STOP. Nothing was sent, nothing outside this folder was changed, and no hold was placed or lifted.

## Outputs written

- `stage-1-matches.csv`
- `stage-1-unallocated.csv`
- `stage-1-report.md`
- `record.md` (this file)
