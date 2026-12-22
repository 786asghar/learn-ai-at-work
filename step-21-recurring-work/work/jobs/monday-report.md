# Job sheet: the Monday aged-debt report

Owner: Rosa, Finance Manager. Version 1, 2 November 2026. The worker runs it; a person checks it.

## 1. Trigger

- **Scheduled:** every Monday at 7:00, as a project task in the cloud project (`learn-ai-at-work-cloud`), so it runs whether anyone's computer is on.
- The as-of date is the run's own Monday. A run for any other date is started by a person, who says the date.

## 2. Reads first

1. `work/case-file.md` - what is known, with its dates, so the run does not re-open settled matters or re-chase paid invoices.
2. `work/brief.md` - the outcome and the format.
3. The five KSoR concepts in `work/ksor/` - the only source for a rule, each cited with its version.
4. Then the data: `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `step-09-month-end-setup/work/month-end/corrections.csv`, `step-09-month-end-setup/work/month-end/october-report.md`.

## 3. Input check (before any work)

The run checks that each input exists and is the one for this week. If a file is missing, empty or older than the week, it **stops** and writes `FAILED.md` with the reason and the file's name. It never uses last week's file in place of this week's, and never guesses.

## 4. What it may do (from the Authority Envelope)

| Act | Rung | What that means here |
| --- | --- | --- |
| Read the files and the policy | observe | Allowed |
| Age the invoices, list bands, hold triggers and reminder stages | observe | Allowed |
| Write its run files in its own folder | execute | Inside `work/runs/monday-report/` only |
| Propose case-file entries | - | It writes them marked *proposed*; a person confirms |
| Approve or lift a hold, send anything, apply a payment, change a limit | never | Out of its hands |

## 5. What it does

1. Read the case file and note the matters still open (paid-but-open invoices, disputed invoices, unallocated payments).
2. Check the inputs (section 3).
3. Age every open invoice as of the Monday: days overdue, and one of the five bands (not yet due, 1-30, 31-60, 61-90, over 90), with the disputed invoices kept out of the bands and shown separately.
4. List the accounts meeting a hold trigger: an invoice more than 60 days overdue, or the balance more than 10 percent over the limit (4.1), with limits from `customers.csv` only (3.2).
5. List the invoices at the 45-day final-notice stage, with who signs.
6. List what needs a person: unallocated payments still awaiting contact, a dispute awaiting a decision, a hold awaiting approval, a notice awaiting signature, a paid-but-open invoice.
7. Write the control totals: open invoices (rows, total), each band (rows, total), the five bands add up to the open total, and the disputed total separately.
8. Write the one-page summary for Rosa and Ben.

## 6. What it writes

In `work/runs/monday-report/<YYYY-MM-DD>/`:

- `report.md` - the summary, with the control totals at the top.
- `aged.csv` - `customer_id | customer_name | invoice_no | due_date | days_overdue | band | open_amount`.
- `holds.csv` - `customer_id | customer_name | trigger | evidence | policy_section`.
- `needs-a-person.md` - each matter, why, and who acts.

Back to `work/case-file.md`: one line under **Run history** - the date, the run's totals, and any new matter it found - marked *proposed, to be confirmed by Rosa*. It changes no other part of the case file.

## 7. Who checks it, and by when

- **Rosa** checks it on Monday by 9:00: the control totals, the hold list, and the disputed invoice kept out of the reminders. She approves or refuses each proposed hold (4.3).
- **Ben** works the reminder and unallocated lists the same morning; he contacts payers within 5 working days (8.2).
- **Amira** is told the same day of a hold on a customer whose limit is above 10,000 (4.3).
- A run nobody checks is not allowed to stay on: if the checks stop, the task is paused.

## 8. How a failure shows (it never fails silently)

- The run writes `FAILED.md` in its date folder when it cannot start (missing input, a total that does not reconcile, a file it may not read).
- Outside the run: if there is no `report.md` for this Monday by 7:30, Rosa treats the run as failed, starts it by hand, and says why in the step's `NOTES.md`. The absence is the alarm, because a run that fails may send nothing at all.
