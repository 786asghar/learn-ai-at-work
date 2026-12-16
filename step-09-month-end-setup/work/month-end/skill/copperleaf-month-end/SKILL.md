---
name: copperleaf-month-end
description: Use when building Copperleaf Supply's month-end receivables report or rerunning the month-end job. It reads the standing instructions, runs the report script for a run date, checks the totals, and lists anything unallocated or needing a person. It drafts only and never sends, changes the ledger or contacts a customer.
---

# Copperleaf month-end

One recurring job: the month-end receivables report, built the same way every time.

## Steps

1. **Read the standing instructions.** Open `step-09-month-end-setup/work/month-end/instructions.md` and follow it exactly. If it and this skill disagree, the instructions win and you say so.

2. **Check the inputs are there.** The run needs `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, the credit and collections policy, and `step-09-month-end-setup/work/month-end/corrections.csv`. If one is missing or unreadable, stop and name it; never fill the gap from memory.

3. **Run the script with the run date.** From the repository root:
   `python step-09-month-end-setup/work/month-end/build_report.py 2026-11-02`
   It writes `step-09-month-end-setup/work/month-end/october-report.md`. Change no other file.

4. **Check the report's totals add up.** The five age bands plus the disputed total must equal the total open. If they don't, stop: the report is wrong and must not be used.

5. **List anything unallocated or needing a person.** Read the report's "Unallocated payments" and "Needs a person" sections aloud, with the amounts: unallocated money (policy 8.2), the disputed invoice (policy 6.2), holds for Rosa to approve (policy 4.3), final notices for Rosa to sign (policy 5.1), and the corrections rows that were applied.

6. **Say what the run used.** Run date, input files and policy version, as the report's header shows. If a figure is compared with step 04's checked figures, say whether they agree.

7. **Stop.** Hand the draft to a person for checking and approval.

## Never

- Never send anything, to a customer or anyone else: no email, letter, statement or notice.
- Never change the ledger, write off a debt, lift a hold, approve a hold or a credit note, or refund.
- Never apply unallocated money by guesswork (policy 8.1), and never edit an existing corrections row: add a new one and say why.
- Never use the archived credit-limit sheet or the old 45-day terms (policy Appendix A).
