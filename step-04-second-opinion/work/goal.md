# Goal and grading guide: one-page bank summary

**Goal.** A one-page summary of what Copperleaf's customers owe, written for Copperleaf's bank as of Monday 2 November 2026, that a lender can read and trust without asking Copperleaf to explain a figure, a term or a band.

**How to grade.** Grade each criterion 1 (not yet), 2 (meets) or 3 (exceeds), quoting the line that earns or loses the grade. Check every figure against `step-02-three-deliverables/work/claude/figures.csv` and every policy claim against `copperleaf/policies/credit-and-collections-policy.md`. The summary is ready when all five are at least 2. A wrong figure cannot be offset by good writing elsewhere: a failed check outweighs a high grade. The guide is fixed; don't rewrite it to fit the draft.

## 1. The right document for the right reader

It is one page, written for the bank rather than Copperleaf's team, dated as of Monday 2 November 2026, and reads as a finished document, not notes or a draft.

- **1 (not yet):** not one page, the as-of date is missing or wrong, it speaks to Copperleaf's staff (internal shorthand, "ask Rosa"), or it still reads as a draft.
- **2 (meets):** one page, clearly for the bank, with the as-of date stated exactly, and it reads as a finished document.
- **3 (exceeds):** as 2, and its opening two or three sentences frame the page: what the bank is looking at and the one thing to take away, so no reader has to reach the end to know why it was sent.

## 2. The total is right and every part adds up

The total owed equals the sum of `amount_open` in `figures.csv` to the cent, every group shown reconciles to it, and one currency is stated once and used throughout.

- **1 (not yet):** the total is missing, wrong or rounded away from the file, the parts shown don't add to it, or no currency is given.
- **2 (meets):** the total matches `figures.csv` to the cent, one currency is stated, and every band or group shown adds up to it.
- **3 (exceeds):** as 2, and the page shows its arithmetic (a table whose rows sum to the total, or the sums written out), so the bank can re-add it without asking for the underlying file.

## 3. Overdue is complete, band by band, and honest

Every age band in `figures.csv` is accounted for, overdue is clearly separated from not yet due, and "overdue" is used as the policy defines it (past the due date and not fully paid). Nothing is silently dropped or reclassified.

- **1 (not yet):** a band is missing or merged without a word, a disputed or not-yet-due amount is counted as overdue (or vanishes), or a figure doesn't match the file.
- **2 (meets):** every band in the file is shown or explicitly accounted for, overdue and not yet due are clearly separated, and each figure matches the file.
- **3 (exceeds):** as 2, and one short line says what the overdue total counts (for example, whether a disputed invoice is inside it or shown beside it, and why), so the page cannot be read two ways.

## 4. The largest single exposure is named, right and in context

The customer with the largest total balance in `figures.csv` (not merely its biggest single invoice) is named, with that balance and its credit limit from `customers.csv`.

- **1 (not yet):** missing; or a single invoice is offered as the largest exposure when a customer's total is larger; or the customer, balance or limit is wrong.
- **2 (meets):** the right customer, with the right total balance and the right credit limit.
- **3 (exceeds):** as 2, and one or two sentences say what it means for the bank: its share of the total, how close it is to its limit, and anything in the policy that applies to it.

## 5. The policy is accurate and nothing needs explaining

Every policy statement can be found in the current policy (version 4.0), including what happens to late accounts: the reminder escalations, the triggers for a hold, who may approve or lift one, and what happens to disputed invoices. No superseded rule from Appendix A is used. Every term, band, abbreviation and customer reference is plain or explained, every figure has a source, and a short Sources line at the end names `figures.csv` and the policy.

- **1 (not yet):** a claim is not in the policy or comes from a superseded rule, a bank reader would have to ask what a term, band, code or customer reference means, or a figure has no source.
- **2 (meets):** the late-account description is accurate, a bank reader with no Copperleaf background understands every word, and the sources are named.
- **3 (exceeds):** as 2, and it separates what the policy does (the chase and hold steps) from who has to act, so the bank sees both the collection discipline and the controls around it.

**Never allowed at any grade:** an invented figure or citation, an estimate presented as a fact, a contact name, email or bank detail, or a recommendation about what the bank should do. If something is not in the two sources, leave it out.
