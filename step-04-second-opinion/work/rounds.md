## Round 1

**Grades:** 1. 2 · 2. 3 · 3. 3 · 4. 3 · 5. 2. All five are at least 2, so by `goal.md`'s bar the summary is ready; no figure failed its check.

### 1. The right document for the right reader - 2

It is one page, addressed to the bank and dated exactly: "**For the bank · As of Monday 2 November 2026 · Copperleaf Supply, finance**", and it reads as a finished document, with no internal shorthand or "ask Rosa".

It does not earn 3 because the opening prose is a methods note, not the framing: "All amounts are in Copperleaf's local currency. Age bands count days after the invoice due date." The takeaway only arrives in the next paragraph: "**In short:** customers owe **36,878.25** in total."

### 2. The total is right and every part adds up - 3

The total matches `figures.csv` to the cent and the page shows its arithmetic in a table whose rows sum to it: "| **Total** | **40** | **36,878.25** |". One currency is stated once ("All amounts are in Copperleaf's local currency") and used throughout, with no mixed symbols.

### 3. Overdue is complete, band by band, and honest - 3

Every band in the file is shown (Not yet due 24 / 18,028.55; 1-30 11 / 12,441.91; 31-60 3 / 3,908.97; 61-90 1 / 1,414.76; Disputed 1 / 1,084.06) and not yet due is separated from past due. It earns 3 with the line that says what the overdue total counts and why: "The disputed invoice belongs to Brickyard Bistro. It is past its due date, but the policy stops reminders for a disputed invoice until the dispute is settled, so it is shown separately from the overdue bands rather than counted as collectable late debt."

One small wrinkle: the policy defines overdue as "past the due date and not fully paid" (Appendix B), which the disputed invoice technically is, while the page uses "overdue" for the chased total only. The page explains this, so it cannot be read two ways, but the wording could be tighter (see change 3).

### 4. The largest single exposure is named, right and in context - 3

"**Largest single exposure: Harbourline Hotels Group.** It owes **10,211.79** across five invoices, 27.7% of everything owed, which is 40.8% of its 25,000 credit limit. Its oldest invoice, for 1,414.76, is 72 days past due, beyond the 60-day point at which the credit policy places an account on hold." Customer, balance, limit, share, closeness to limit and the applicable policy point are all present and all correct.

### 5. The policy is accurate and nothing needs explaining - 2

Every policy statement I checked is in version 4.0: 30 days from the invoice date, the 7/21/35/45/60 chase schedule, the 10%-over-limit hold, lifting a hold only for a cleared cause or an agreed written plan, no automatic reminders, disputed invoices, and the credit-note/write-off levels. The sources are named: "**Sources:** figures.csv (invoice balances, due dates and age bands); credit-and-collections-policy.md, version 4.0; customers.csv (credit limits, the only valid source under policy section 3.2)."

It does not earn 3 because it does not separate the chase steps from who acts. The schedule is a bare list ("7 days: friendly reminder email", "21 days: second reminder, with a statement", "35 days: phone call to the customer's accounts contact") with no owner, though policy 5.1 names one for every step (Credit Controller, and the Finance Manager for the 45- and 60-day steps). For holds it gives only "only the Finance Manager may lift the hold"; policy 4.3 also says the Credit Controller proposes a hold and the Finance Manager approves it (with the Owner told the same day above 10,000).

### Figure checks against figures.csv

Checked row by row and by grouping the file:

- Total: 36,878.25 over 40 invoices - matches.
- Bands: Not yet due 18,028.55 (24), 1-30 12,441.91 (11), 31-60 3,908.97 (3), 61-90 1,414.76 (1), Disputed 1,084.06 (1) - each matches, and the five rows sum to 36,878.25.
- Overdue (past due, not disputed): 17,765.64 - matches. Overdue plus disputed: 18,849.70 - matches. Not yet due 18,028.55, and 18,849.70 + 18,028.55 = 36,878.25.
- Largest customer: Harbourline Hotels Group, 10,211.79 across 5 invoices (no single invoice is larger). 27.7% of the total and 40.8% of the 25,000 limit both recompute correctly.
- Oldest Harbourline invoice INV-4141, 1,414.76, 72 days overdue - matches.
- "no account is over its limit": I added each customer's balance and compared it with `customers.csv`; the closest is The Lantern Room at 6,484.91 against 7,000, and none is over.

### The three changes that would most improve it

1. **Lead with the takeaway.** Move the "**In short:** ..." paragraph above the currency/band note, or fold that note into it, so the opening lines frame the page and criterion 1 reaches 3.
2. **Put the "who" back into the late-account section.** Give each chase step its owner from policy 5.1, and add who proposes and approves a hold (4.3) next to who lifts it. This is the one thing between the page and criterion 5's 3, and it is exactly the control a lender wants to see.
3. **Make "overdue" unambiguous.** Either label the two totals ("17,765.64 chased overdue" and "18,849.70 overdue in total"), or say that the disputed 1,084.06 is past due and unpaid - so the policy would call it overdue - and is shown beside the rest only because reminders stop. This removes the one place where a careful reader could apply the policy's own definition and get a different number.

## Round 2

**Grades:** 1. 3 · 2. 3 · 3. 3 · 4. 3 · 5. 3. All five are now 3; nothing on the rubric holds it back.

### 1. The right document for the right reader - 3

The page now opens with the framing, before the methods note: "**In short:** customers owe **36,878.25** in total. **18,849.70** of that is overdue (past due and unpaid, as the policy defines it): **17,765.64** is being chased through the reminder schedule, and **1,084.06** is disputed, with reminders paused. The remaining **18,028.55** is not yet due." The currency/band note now follows it ("All amounts are in Copperleaf's local currency; age bands count days after the invoice due date."), so the first prose a reader meets says what they are looking at and the one thing to take away. Still one page, addressed "**For the bank · As of Monday 2 November 2026 · Copperleaf Supply, finance**", and finished.

### 2. The total is right and every part adds up - 3

The table is unchanged and its rows sum to "| **Total** | **40** | **36,878.25** |", which matches `figures.csv` to the cent. One currency is stated once and used throughout, with no mixed symbols.

### 3. Overdue is complete, band by band, and honest - 3

The wording now uses the policy's own definition: "**18,849.70** of that is overdue (past due and unpaid, as the policy defines it)" and "By the policy's definition it is overdue too - past due and unpaid - but reminders stop for a disputed invoice until the dispute is settled, so it is listed separately from the chased bands rather than counted as collectable late debt." Every band is shown (Not yet due 24 / 18,028.55; 1-30 11 / 12,441.91; 31-60 3 / 3,908.97; 61-90 1 / 1,414.76; Disputed 1 / 1,084.06), not yet due is separated, and the disputed amount can no longer be read two ways.

### 4. The largest single exposure is named, right and in context - 3

Unchanged and correct: "**Largest single exposure: Harbourline Hotels Group.** It owes **10,211.79** across five invoices, 27.7% of everything owed, which is 40.8% of its 25,000 credit limit. Its oldest invoice, for 1,414.76, is 72 days past due, beyond the 60-day point at which the credit policy places an account on hold."

### 5. The policy is accurate and nothing needs explaining - 3

The chase list now names an owner at every step, matching policy 5.1's Who column: "7 days: friendly reminder email - Credit Controller", "21 days: second reminder, with a statement - Credit Controller", "35 days: phone call to the customer's accounts contact - Credit Controller", "45 days: final notice, signed and sent by the Finance Manager", "60 days: account placed on hold - Finance Manager". The hold paragraph now gives propose, approve and lift: "The Credit Controller proposes a hold and the Finance Manager approves it (when the customer's limit is above 10,000, the Owner is told the same day)... only the Finance Manager may lift the hold, once the cause is cleared or a written payment plan is agreed." The chase and the controls around it are now separate, and the sources are still named at the end.

### Figure checks, again

Re-added against `step-02-three-deliverables/work/claude/figures.csv`; the numbers are unchanged and all still match:

- Total: 36,878.25 over 40 invoices - matches.
- Bands: Not yet due 18,028.55 (24), 1-30 12,441.91 (11), 31-60 3,908.97 (3), 61-90 1,414.76 (1), Disputed 1,084.06 (1) - each matches, and the five rows sum to 36,878.25.
- Overdue: 17,765.64 chased plus 1,084.06 disputed = 18,849.70 - matches; 18,849.70 + 18,028.55 = 36,878.25.
- Largest customer: Harbourline Hotels Group, 10,211.79 across 5 invoices; 27.7% of the total and 40.8% of the 25,000 limit both recompute correctly.
- Oldest Harbourline invoice INV-4141, 1,414.76, 72 days overdue - matches.
- "no account is over its limit": still true; the closest is The Lantern Room at 6,484.91 against 7,000.

### What still holds it back

Nothing on the five criteria: all are 3. These are minor polish only, and none loses a grade:

- "**17,765.64** is being chased through the reminder schedule" (line 5): part of that band is under 7 days overdue, so no reminder has gone yet; "is in the reminder schedule" would be exact.
- Harbourline already meets the 60-day hold trigger (line 20), but the page doesn't say whether it is on hold. `customers.csv` shows its account status as "Active - under review", so a bank reader may ask. Leaving it out is safer than guessing, but it is the obvious next question.
- "Copperleaf's local currency" is still unnamed. If the sources don't give a currency, that is the honest choice, but the bank may still ask which one.
