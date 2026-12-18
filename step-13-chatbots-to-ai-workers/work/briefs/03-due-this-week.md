# Brief 3: what falls due this week

## The brief

> From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.

Source: `step-05-behind-the-screen/start/figures.csv` (the checked copy: `step-04-three-deliverables/work/claude/figures.csv` is not present in this working copy).

## The result

| Invoice | Customer | Amount | Due date |
| --- | --- | ---: | --- |
| INV-4247 | Bluebell Tea House | 50.50 | Wednesday 4 November 2026 |
| INV-4251 | Corner Cup Coffee Co. | 818.52 | Friday 6 November 2026 |
| **Total** | | **869.02** | |

Two open invoices fall due in the week. Both dates are inside the range: Monday 2 and Friday 6 November are included, and the other days between them. No invoice is due on Monday 2 November.

The amount is what is still open on each invoice, not the invoice's original amount. INV-4247 was for 100.99, and payment PAY-9035 of 50.49 arrived last week, leaving 50.50.

## The check prompt

> Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

## The check's answer

- **Only the files named:** yes. The list and total come from `step-05-behind-the-screen/start/figures.csv`; `copperleaf/invoices.csv` and `copperleaf/payments-week-44.csv` were opened only to check the part payment, not to build the list.
- **Each figure's source:** INV-4247, 50.50 and INV-4251, 818.52 are rows of `figures.csv` (`amount_open` and `due_date`); 869.02 is their sum.
- **Anything a guess?** No. The range is inclusive on both ends, so Friday 6 November is in.
- **Any file changed?** No. Only this file was written.
