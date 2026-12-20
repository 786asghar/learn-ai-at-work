# Stage 1 report: match the payments

Run in `step-17-four-part-brief/work/runs/fresh/`, as of Monday 2 November 2026 (`2026-11-02`). Stage 1 only: I stopped here, as the brief says. Nothing was sent, and no hold was placed.

## Control totals

| | Rows | Total |
| --- | --- | --- |
| Payments in (`payments-week-44.csv`) | 42 | 31,367.91 |
| Matched (applied to invoices) | 39 | 29,450.15 |
| Unallocated (needs a person) | 5 | 1,917.76 |

Payments in = matched + unallocated: 29,450.15 + 1,917.76 = 31,367.91, re-added from the two files and equal to the payments file's own total.

The rows do not add up (39 + 5 is not 42) because two payments take two lines: PAY-9036 is split (281.05 matched, 120.00 unallocated) and PAY-9038 pays two invoices. By payment: 38 payments appear in the matches file, 4 are fully unallocated, and 42 minus PAY-9036's and PAY-9038's second lines gives 40 payments with exactly one line.

How to re-add the matched total from `stage-1-matches.csv` alone: it is the sum of `invoice_open_amount` (29,500.65) less 50.50, because PAY-9035 paid 50.49 of INV-4247's 100.99 (Rosa approved the part payment) and the column shows the invoice's open amount, not what was applied. Every other row applied exactly its `invoice_open_amount`.

## What decided each match

- **34 rows by `reference`:** the reference named one invoice, and the payment equalled what was still open on it.
- **5 rows by a confirmed allocation in the step 9 corrections file** (the brief's context names it as a source that wins):
  - PAY-9035, INV-4247, 50.49: part payment approved by Rosa (50.50 stays open).
  - PAY-9036, INV-4242, 281.05: approved by Rosa; the extra 120.00 stays unallocated.
  - PAY-9037, INV-4220, 495.46: reference `OCT STATEMENT`, confirmed by Ben by phone.
  - PAY-9038, INV-4197 1,395.69 and INV-4256 1,442.92: approved by Rosa; the split matches Westgate's remittance advice of 29 October (1,395.69 + 1,442.92 = 2,838.61).
- **No row needed `exact amount`:** every payment whose reference identified no invoice had no unique open invoice of the same amount.

Limits and terms were read only from `customers.csv`; the archive sheet was not opened.

## Payments that need a person (5)

| Payment | Customer | Amount | Why | Policy |
| --- | --- | --- | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | Reference and amount fit INV-4122, which is already paid in full | 8.1 |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Payer not on the customer list; `KESTREL 2211` is no invoice number; no open invoice of 640.00 | 8.1 |
| PAY-9036 | Station Square Kiosks | 120.00 | Overpayment after Rosa's 281.05; the customer asks for a refund to new bank details | 8.1, 8.3, 9.4 |
| PAY-9042 | Little Fern Café | 212.40 | `INV-9999` does not exist; no open invoice of 212.40 for this customer | 8.1 |
| PAY-9039 | Sunny Side Diner | 792.45 | Same invoice, amount and reference as PAY-9001: possible duplicate | 8.1 |

None was applied to an invoice. Each has its rows compared in `stage-1-unallocated.csv`, so a person can check it without redoing the matching.

## Notes on the brief

- **`match_basis` has no value for a correction.** The brief lists `reference`, `remittance` and `exact amount`, but its context also makes the corrections file a source that wins. I wrote `correction` for the five rows it settled. PAY-9038 could equally be `remittance`.
- **No applied-amount column.** With one payment split over two invoices (PAY-9038) and one part payment (PAY-9035), the `amount` and `invoice_open_amount` columns cannot be added up to the matched total. The reconciliation above is how I made the total checkable from the brief's columns.
- **Two cases the brief left open:** a payment whose invoice is already paid, and two payments for one invoice. Both went to a person rather than being decided by me.
- **"Every payment has exactly one line" (Done when)** is not met by the two split payments, which have two lines each.

## For the stop check

Compare these totals, and the five payments above, with step 03's checked matches. That file is not in this workspace, so I could not compare them myself.
