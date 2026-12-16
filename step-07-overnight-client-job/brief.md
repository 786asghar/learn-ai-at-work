# Brief: overnight statement pack (Step 07)

## Outcome
For every Copperleaf customer with at least one invoice past its due date on
**Monday 2 November 2026**, produce:
1. a statement of the account, and
2. where section 5.1 of the credit and collections policy calls for one, a
   draft reminder for the **highest stage reached**,
so Rosa can check and sign them in the morning.

## Before you start
- Read AGENTS.md and follow it.
- This is a draft-only job. Send nothing, contact nobody, commit nothing,
  push nothing.

## Inputs (use only these)
- step-04-three-deliverables/work/claude/figures.csv: open invoices and
  days overdue
- copperleaf/customers.csv: customer names and contact details
- copperleaf/policies/credit-and-collections-policy.md: the schedule and rules

Treat "days overdue" as at 2 November 2026. If figures.csv was calculated
as of a different date, don't guess: list it under "Needs a person".

## Rules to apply
- **Stage per customer:** take the oldest eligible overdue invoice and apply
  the section 5.1 schedule. Draft one reminder, for the highest stage reached.
  In each reminder, state the stage and the policy section it follows.
- **Disputed invoices (6.2):** leave them out of reminders and out of the
  amount the reminder asks for. Show them on the statement marked
  "in dispute". If a customer has only disputed overdue invoices, they get a
  statement and no reminder.
- **45-day final notice:** drafted for signature by the Finance Manager
  (5.1, 11).
- **60 days:** a hold is proposed by the Credit Controller and approved by
  the Finance Manager (4.3). Draft the proposal as a note for the Finance
  Manager's approval. Do not state that a hold has been applied.
- **Contact names (10.2):** leave them out. Address every letter to
  "[Customer name] accounts team". Don't use the contact name or any
  personal detail from customers.csv.
- **Anything that doesn't fit the policy** (missing customer, unclear stage,
  conflicting figures, no matching row in customers.csv, a stage the policy
  doesn't cover): don't guess. Write it in index.md under "Needs a person".

## Output
All files go in step-07-overnight-client-job/work/statement-pack/ and nowhere else.

**One file per customer**, named `<customer_id>-<short-name>.md`:
1. Statement first: customer name and ID, statement date (2 November 2026),
   each open invoice (number, invoice date, due date, amount, days overdue,
   status, with disputed ones marked "in dispute"), and the total balance
   and the overdue balance.
2. Below it, if one is due, the draft reminder, headed **"DRAFT, NOT SENT"**.
   It should say the stage and the policy section, address the accounts
   team, list the undisputed overdue invoices, and leave a signature block
   for the right signer.

**index.md**: a table of every customer in the pack with these columns:
customer ID, customer, balance, stage, file name. Then a section
**"Needs a person"** listing every exception and anything you were unsure of.
If there are none, say "None".

## Do not
- Edit any file outside step-07-overnight-client-job/work/statement-pack/
- Touch any README.md or anything in the copperleaf folder
- Invent figures, dates, wording of policy, or customer details
- Send, email, message, pay or delete anything, or contact a customer

## Done when
- Every customer with an overdue invoice on 2 Nov 2026 has a file and a row in
  index.md.
- Every reminder shows its stage and policy section and is marked
  "DRAFT, NOT SENT".
- Rosa can check and sign each pack from the files alone.
- In your final message, give the number of customers, the number of reminders
  by stage, and the "Needs a person" items. Stop there.