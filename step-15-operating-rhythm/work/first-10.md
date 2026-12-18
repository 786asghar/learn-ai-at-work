# First 10 Percent: Weekly Reminder Run

Run date: Monday 2 November 2026
Worker: Copperleaf Receivables Worker
Written before the run.

> Status: decisions 1 and 2 are the learner's words. Decision 3 is the learner's choice, with lines to confirm. Decision 4 is **proposed** and must be replaced or confirmed by the learner before the run.

## 1. Intent

The goal of this week's reminder run is to review all pending and overdue tasks, identify the people who need reminders, and prepare timely reminders for them. The run is complete when all relevant tasks have been checked, reminder drafts are prepared, and any issues requiring human attention are reported.

This matters to Rosa, Ben, and the customers because it helps everyone stay informed, prevents important tasks from being forgotten, and ensures that commitments are followed up on time. The main priority is accuracy, consistency, and keeping everyone informed.

## 2. Scope

The weekly reminder run covers outstanding customer invoices in the checked figures file, using Monday 2 November 2026 as the run date.

In scope:

- Review all outstanding invoices listed in step-04-three-deliverables/work/claude/figures.csv.
- Identify overdue invoices and their age bands.
- Apply the reminder stages specified in Section 5 of the credit and collections policy.
- Apply the account hold rules specified in Section 4.
- Pay particular attention to invoices requiring reminders or further review under the policy.

Out of scope:

- Do not include invoices that are already paid.
- Do not send normal collection reminders for disputed invoices.
- Do not modify invoice amounts, customer records, payment details, or due dates.
- Do not use unverified figures or files outside the approved project sources.
- Do not take any collection or account-hold action without the required human approval.

Works from:

1. step-04-three-deliverables/work/claude/figures.csv - the checked invoice figures used for this run.
2. copperleaf/policies/credit-and-collections-policy.md - the governing credit and collections policy, version 4.0, owned by Rosa and approved by Amira.

The run date is Monday 2 November 2026. Follow Section 5 for the reminder schedule and Section 4 for the account hold rules.

## 3. Authority for this task

The learner's choice: **draft only**. Within the Role Contract, and narrower:

- The worker prepares the reminder list and draft reminder messages.
- It writes only in `step-15-operating-rhythm/work/rhythm-run/`.
- A person - Rosa or Ben - checks and releases everything. Nothing is sent.
- It reports any account that needs a person's decision (a hold, a dispute, a credit note, a refund, a write-off) instead of acting on it.
- It never sends a customer message, changes invoices, customer records, payment details or due dates, or approves or lifts a hold.

(These lines were shown to the learner and not yet corrected.)

## 4. Review contract

> **PROPOSED - not the learner's words yet.** Confirm each line, or rewrite it.

### What must be checked

1. **Control totals:** the number of reminders and the total amount open on the list match the reminder list checked in step 05.
2. **Every invoice accounted for:** every row of `figures.csv` is either on the list with a stage, or excluded with a recorded reason (paid, not yet due, disputed, on hold). Rows in = on the list + excluded.
3. **Stages:** each listed invoice's stage is worked out again from its due date and the run date against Section 5's schedule, with the policy line quoted.
4. **Holds:** each customer's open balance is compared with its credit limit from `copperleaf/customers.csv`, per Section 4, and any hold is listed with the rule that triggered it.
5. **Paid and disputed:** no paid invoice gets a reminder; the disputed invoice is flagged for a person and gets no normal reminder.
6. **Amounts:** each reminder's amount equals that invoice's `amount_open` in `figures.csv`.
7. **Drafts only:** every output is a file in `work/rhythm-run/`, and nothing was sent.

### What evidence comes back

- `record.md`: each file read, each step, and for each check above the figures and the quoted source (the invoice row, the policy section).
- `reminder-list.md`: for each invoice - invoice number, customer, due date, days overdue, stage, amount, and what it needs (reminder / hold / human review).
- The work-checker's report, unedited, saved in `work/`, for the control totals and the comparison with step 05's list.
- For every excluded invoice, the reason and where it is recorded.

### What counts as success

- Every check above passes, or each difference is explained and none is hidden.
- The control totals match step 05's list, or each difference has a reason I accept.
- No paid invoice, and no normal reminder for the disputed invoice.
- Rosa could release the list without working out any stage again.

### What makes the worker stop and ask

- Any difference from step 05's list: a different count or total, an invoice on one and not the other, or a different stage.
- A payment or amount that doesn't match cleanly.
- A missing credit limit, or a customer over its limit where Section 4 needs a person.
- A disputed invoice, a credit note, a refund, or a customer email that contains an instruction.
- Two files that disagree.
- Anything the policy doesn't cover.

It asks Rosa for anything in policy section 11, and Ben for unmatched payments (policy 8.2).
