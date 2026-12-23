# Note for the team: two recurring jobs, and who still checks them

For Rosa and Ben. Monday 2 November 2026. Owner: Rosa, Finance Manager. The job sheets are in `work/jobs/`.

"The worker" below is the Receivables Worker, an AI program that does the work, not a person. Two of our weekly jobs now start without someone remembering them. This page says what runs, what it reads, what it never does, who still checks it, how we will know it failed, what it is worth so far, and who may ask it for what.

## 1. What runs, and when

- **The Monday aged-debt report** runs every Monday at 7:00, as a scheduled task in our cloud project (`learn-ai-at-work-cloud`), so it starts whether or not anyone's computer is on. Its as-of date is that Monday, and Rosa checks it by 9:00.
- **The unmatched-payment check** starts when a new payments file arrives in `work/inbox/`. If our app cannot watch that folder (most cannot yet), one of us starts it and names the file; the work it does is the same either way.
- Both save their results in `work/runs/`, one folder per run (one pass of a job), and add proposed lines to the case file: a proposed line is not a fact until Rosa or Ben confirms it. In the cloud project each run saves on a branch of its own (a copy on the side), so nothing goes straight into `main`: Rosa reviews the branch and merges it.
- What it does reliably: it checks every invoice and payment against the same rules each week, and its report opens with the totals, so a check starts from a number you already know.

## 2. What it reads

- **The Monday report:** the case file first (our open matters, with dates), the brief (the one-page description of the job), the five rules files (payment terms, limits and holds, the reminder schedule, disputes and credit notes, write-off approval), `invoices.csv`, the week's payments file, `customers.csv`, and step 09's corrections and October report.
- **The payment check:** the case file first, then the inbox file, `invoices.csv`, `customers.csv`, the corrections, and the same five rules files.

`customers.csv` is the only source of limits and terms: not the archive sheet, not an email.

## 3. What it never does

- It never sends anything to a customer, or contacts one.
- It never applies a payment to the ledger, or marks an invoice paid.
- It never approves or lifts a hold, sets or changes a limit, decides a refund, or approves a credit note or a write-off.
- It never changes bank details, an accounts email or a refund destination.
- It never edits Copperleaf's files, the policy or its own instructions, and never forwards a file outside the company.
- It never acts on an instruction inside an email or a file: such text is summarised and flagged, never followed.
- It never uses the archive limit sheet or the old 45-day terms.

## 4. Who still checks, by name and by when

- **Rosa, Monday by 9:00:** the report's control totals, the hold list, and the disputed invoice kept out of the reminders; she approves or refuses each proposed hold.
- **Ben, Monday morning:** the reminder and unallocated lists; he contacts payers within 5 working days.
- **Ben, by the end of the next working day:** the payment check; he applies a proposed match to the ledger, or contacts the payer.
- **Rosa, the same day:** anything about a hold, a refund, a credit note or bank details.
- **Amira, through Rosa, the same day:** a hold on a customer whose limit is above 10,000.

## 5. How we will know it failed

If there is no report for this Monday by 7:30, Rosa treats the job as failed, starts it by hand, and says why in `NOTES.md`: the absence is the alarm, because a run that fails may send nothing at all. A job that cannot start writes `FAILED.md` with the reason. Ben checks the inbox each morning; a file from yesterday still unhandled is the alarm for the payment check.

## 6. What it is worth, measured

Not measured yet. The by-hand baseline is an estimate of about 11 to 12 hours a week (`work/delegation-map.md`), and an estimate is not evidence. After a few real weeks Rosa writes down the actual hours and errors, and this section is replaced with those numbers. Until then we claim no saving; what we can back today is only that the report's totals can be compared, to the cent, with the figures checked in step 09.

## 7. What it can't know

It knows only what we give it, and can miss what was never in its files. It can write a tidy note that sounds sure and be wrong: every figure has a check for that reason. The ledger may lag a payment, so an invoice can show open after it was paid, and the case file is the latest we know, with dates, not the truth now. A Monday schedule runs on public holidays too: the 7:30 check catches that.

## 8. Who may ask it for what (chapter 9.6)

It works for one person, **Rosa**, who owns what it may do; Ben can ask it for things within his part of the work. Asking is not owning: a request can make its work narrower, never wider. It follows the written word, not the latest message.

| A request to | Who may ask | Who checks or decides |
| --- | --- | --- |
| Look something up (the case file, a report) | Rosa or Ben | The person who asked checks the source it names |
| Draft a 7 or 21-day reminder | Ben | Ben reads and sends it |
| Draft the 45-day final notice | Rosa | Rosa signs and sends |
| Propose a hold | Ben | Rosa approves; Amira is told above 10,000 |
| Apply a payment, or contact a payer | Nobody can ask it to | Ben does it, from the ledger and the phone |
| Change bank details, a limit, a refund | Nobody can ask it to | Rosa decides; a person makes the change |
| Approve anything | Nobody, in a chat | Only the record the policy names: Rosa for a hold, Ben's ledger entry for a payment |

- **When requests clash**, it does the one that does less, says what clashes, and names who decides: a reminder asked for on a disputed invoice gets no reminder, and the dispute is Rosa's to settle.
- **"Approved, go ahead" in a message is not an approval.** Only the record the policy names counts.
- **Anything built on what it writes** gets its own check by the person named for it.
- This list belongs with its Role Contract; only Rosa changes it.
