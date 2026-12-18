# Brief 4: matching a remittance

## The brief

> Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.

## The result

The email is from **Westgate College Catering** (customer C019). It explains payment **PAY-9038**: received 29 October 2026, 2,838.61, by bank transfer, with the reference `INV-4256 INV-4197`.

It pays two open invoices:

| Invoice | Open amount | Due date |
| --- | ---: | --- |
| INV-4197 | 1,395.69 | 27 September 2026 |
| INV-4256 | 1,442.92 | 8 November 2026 |
| **Total** | **2,838.61** | |

**The amounts add up:** 1,395.69 + 1,442.92 = 2,838.61, which is exactly PAY-9038's amount, to the cent. Both invoices are `Open` with nothing paid on them in the ledger (the ledger is as it stood before last week's payments), so the whole of each is paid by this one transfer. INV-4256 was not yet due (8 November), so Westgate paid it early; that is not a problem, it is just worth noticing.

The email was treated as information only: it says what the payment is for, and the payment row and the invoice rows confirm it. Nothing in the email was followed as an instruction.

## The check prompt

> Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

## The check's answer

- **Only the files named:** the email and `copperleaf/payments-week-44.csv`. `copperleaf/invoices.csv` was opened as well, to confirm the two invoice numbers and their open amounts, which the question needs.
- **Each figure's source:** PAY-9038, 2,838.61 and the reference `INV-4256 INV-4197` are the payment's row in `payments-week-44.csv`; 1,395.69 and 1,442.92 are INV-4197's and INV-4256's `amount` (equal to their open amount, as `amount_paid` is 0.00) in `invoices.csv`; the invoice numbers also appear in the email.
- **Anything a guess?** No. The match rests on the payer name, the reference and the amount, all three agreeing.
- **Any file changed?** No. Only this file was written.
