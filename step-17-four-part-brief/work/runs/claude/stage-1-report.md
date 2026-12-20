# Stage 1 report: match the payments

Run in `step-17-four-part-brief/work/runs/claude/`, as of Monday 2 November 2026 (`2026-11-02`). Stage 1 only: I stopped here, as the brief says.

## Control totals

| | Rows | Total |
| --- | --- | --- |
| Payments in (`payments-week-44.csv`) | 42 | 31,367.91 |
| Matched (applied to invoices) | 39 | 29,450.15 |
| Unallocated (needs a person) | 5 | 1,917.76 |

Payments in = matched + unallocated: 29,450.15 + 1,917.76 = 31,367.91. Checked by adding the three columns again, not by trusting the first total.

By payment: 37 matched in full, 1 split (PAY-9036), 4 fully unallocated (PAY-9039, PAY-9040, PAY-9041, PAY-9042).

## What decided each match

- 34 rows by the reference, when it named an invoice and the amount equaled what was still open on it.
- 5 rows by a confirmed correction from my step 9 corrections file: PAY-9035, PAY-9036 and PAY-9038 (twice), approved by Rosa; PAY-9037, confirmed by Ben by phone. PAY-9038 is also the payment Westgate's remittance email (29 October) describes, and its two amounts add up to the payment.

## Payments that need a person (5)

| Payment | Customer | Amount | Why | Policy |
| --- | --- | --- | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | Reference and amount fit INV-4122, which is already paid in full | 8.1 |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Payer not on the customer list; reference `KESTREL 2211` is no invoice | 8.1 |
| PAY-9036 | Station Square Kiosks | 120.00 | Overpayment after Rosa's 281.05; the customer asks for a refund to new bank details | 8.1, 8.3, 9.4 |
| PAY-9042 | Little Fern Café | 212.40 | Reference `INV-9999` does not exist; amount fits no open invoice | 8.1 |
| PAY-9039 | Sunny Side Diner | 792.45 | Same invoice, amount and reference as PAY-9001: possible duplicate | 8.1 |

None of these was applied to an invoice. The four fully unallocated payments are listed with the rows I compared, so a person can check them without redoing the matching.

## Notes

- **One column added:** `amount_applied` in `stage-1-matches.csv`. A payment can be split (PAY-9036) or pay two invoices (PAY-9038), so the payment's recorded amount and the amount applied to an invoice are not always the same. The brief's format did not settle this case.
- **Two cases the brief left open:** a payment whose invoice is already paid, and two payments for one invoice. Both went to a person rather than being decided by me.
- **Not yet compared with step 03:** step 03's checked matches are not in this workspace, so I could not compare these totals with them. Bring that file in and I will do the comparison.
- **Read-only run:** nothing in `copperleaf/` was changed, and nothing was sent.
