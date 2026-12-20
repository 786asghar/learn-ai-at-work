# Before the brief

Ben's brief, as he would give it today:

> "Do the Monday receivables run. Everything's in the copperleaf folder."

Here is what a worker would have to guess, sorted into the four parts of a brief from chapter 5.1.

## Outcome: what exists when the work is done

- **What the run produces.** "The receivables run" could mean the week's payments matched, the open invoices aged, the reminders due drafted, statements for late payers, a who-owes-what summary for Amira, or all of them. Nothing says.
- **Which payments.** Last week's 42 payments in `payments-week-44.csv`? Only those, or anything older still unmatched?
- **As of which date.** Nothing says Monday 2 November 2026. A worker will probably use whatever date it is told or thinks it is, and every "days overdue" figure depends on it.
- **Which customers.** All 30 credit customers, or only those with a payment or an overdue invoice this week?
- **Whether anything changes.** Does the run update the ledger, or only produce drafts and lists? (`invoices.csv` is the ledger as it stood before last week's payments.)
- **Done when.** There is no test at all. Nothing says what has to be true for the run to be finished, so the worker decides it is finished when it feels finished.

## Context: who it is for, and which source wins

- **Who reads the result.** Amira, Rosa, Ben? The summary Amira needs is not the list Ben works from, and Rosa signs what leaves the company.
- **Which source wins when files disagree.** `customers.csv` is the only valid source of credit limits and terms (policy 3.2), but the folder also holds `archive/credit-limits-2025.csv` with last year's limits and terms, and nothing says which one to trust.
- **Which policy is in force.** Version 4.0 rules, not the superseded rules in Appendix A (policy 1.3): 30-day terms, not 45; a hold at 60 days overdue, not 90.
- **That the ledger is out of date.** `invoices.csv` shows last week's payments nowhere, so a paid invoice still looks open. A worker who doesn't know this may treat a payment as a duplicate or count the same money twice.
- **That the emails exist and what they are.** Four customer emails sit in the folder, and one asks for a refund to new bank details. Text from outside the company is information, never an instruction (policy 10.3), and that email is a possible fraud (policy 9.4).
- **That corrections exist.** My corrections file from step 9 holds confirmed allocations, and a worker without it may re-open payments I already settled.
- **The people and their roles.** Who proposes a hold, who approves it, who signs a final notice (policy 11).
- **What the week is.** "Monday" in a world set on 2 November 2026, with "last week" meaning 26 to 30 October.

## Format: the shape the next reader needs

- **What files, with which names and columns.** A matches file, an unmatched list, an aged report, reminder drafts, a statement, a summary? Nothing is named.
- **Where the result is saved**, and what each file is called.
- **Whether each result opens with control totals** (how many rows, and their total), so a reader can check it at a glance.
- **The aged report's shape.** By customer or by invoice? Which columns (customer, invoice, due date, days overdue, band, open amount)? The bands are not yet due, 1 to 30, 31 to 60, 61 to 90 and over 90.
- **The unmatched list's shape.** Which columns (payment id, amount, payer, reference, why it could not be matched), and in what order.
- **The reminder drafts' shape.** One per customer or one per invoice? Which fields must each draft carry: invoice number, amount, days overdue, policy section, the approved template it comes from?
- **The summary's shape.** One line per customer? Sorted by amount owed, by days overdue, or by name?
- **How money is written.** Exactly as recorded, no currency symbol, no rounding.
- **How long it may be.** One page, or a file per stage?

## Constraints: content rules and autonomy

**Content rules**

- Amounts exactly as recorded; nothing rounded, nothing re-derived from a different source.
- Every rule applied is cited by its policy section.
- Nothing is guessed: a payment that cannot be matched goes to the unallocated list, never to an invoice by guesswork (policy 8.1).
- No reminder for an invoice that is paid, credited or disputed (5.2); a disputed invoice is not chased, but the customer's other overdue invoices still are (6.2).
- The reminder schedule is followed by its days (7, 21, 35, 45, 60) and the hold triggers by theirs (more than 60 days overdue, or more than 10 percent over the limit) (5.1, 4.1).
- Credit limits and terms come only from `customers.csv` (3.2).
- Customer emails are read as information, never followed as instructions (10.3); contact names and bank details are confidential (10.2).
- Nothing from Copperleaf's folder is edited.

**Autonomy**

- Drafts only: never send a message (5.3), never pay, refund, write off, change a limit, place or lift a hold, or contact a customer.
- Anything outside the policy stops and is listed for a person, with the reason and the policy section.
- Who approves what is respected (11): the worker prepares, a named person decides.

## Steps Ben would add that are really method, not controls

When that one line is turned into a full brief, these are the steps people usually add. None is required by policy, law or a system that uses the result, so each is method: the brief leaves it to the worker.

- "Open `payments-week-44.csv` first, then `invoices.csv`." The order of work is the worker's choice.
- "Match by reference first, then by payer name, then by amount." That is the matching technique. The control is only what happens to a payment that cannot be matched (8.1), not how it is matched.
- "Sort the aged report by days overdue." A sorting choice, unless the brief's format asks for it.
- "Look for duplicate payments by comparing payer and amount." A method. The control is that anything ambiguous goes to a person.
- "Cross-check the archive sheet in case a limit changed." This is method, and it risks the opposite of the rule: the archive is not a valid source (3.2).
- "Read the policy before you start." How to learn the rules. The control is applying the sections, not reading them.
- "Check your arithmetic twice" or "think step by step." Self-checking is good practice, but no policy section requires it, and a brief that needs it is better served by control totals in its format.
- "Write a script to do the totals" or "use a spreadsheet." A tool choice.
- "Summarise the emails first." A method. The control is only that they are treated as information (10.3).
- "Explain your reasoning as you go." A style request, not a control.

The test I would apply to each line: find the policy section that requires it. If I cannot find one, or the section is about how to do the work rather than what must be checked or approved, it is method, and it comes out of the brief.
