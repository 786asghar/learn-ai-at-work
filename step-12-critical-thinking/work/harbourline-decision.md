# Harbourline Hotels Group (C001): decision note

For Rosa, Finance Manager, and Amira, Owner. Prepared 2 November 2026 from the 2 November ledger.

Sources: `figures.csv` (2 November ledger), `customers.csv`, Harbourline's email of 29 October 2026, Credit and Collections Policy v4.0.

## The decision

Whether to place Harbourline's account on hold - stopping new deliveries on credit - and what would lift it.

**Who decides:** Rosa, the Finance Manager. She approves a hold (policy 4.3) and alone may lift it (4.4). Amira, the Owner, is told the same day because Harbourline's limit is above 10,000 (4.3).

## The facts

- Harbourline has five open invoices: INV-4141 (due 22 Aug, 72 days overdue, 1,414.76), INV-4161 (due 5 Sep, 58 days, 1,115.12), INV-4193 (due 25 Sep, 38 days, 2,583.78), INV-4207 (due 4 Oct, 29 days, 2,852.39) and INV-4238 (due 28 Oct, 5 days, 2,245.74). Source: `figures.csv`.
- The open balance is 10,211.79 against a 25,000 credit limit (about 41% of it). Account status: "Active - under review". Source: `figures.csv` for the balance; `customers.csv` for the limit and status.
- The 60-day hold trigger is met by INV-4141 (72 days). The over-limit trigger is not met (41% is far below 110%). Source: policy 4.1; the figures above.
- While an account is on hold, no new orders are delivered on credit. Source: policy 4.2.
- The reminder schedule is behind on paper: INV-4141 is past the 45-day final-notice and 60-day hold stages; INV-4161 (58 days) is also past 45; INV-4193 (38 days) is past 35. Whether any reminder was actually sent is not recorded in the files. Source: policy 5.1; `figures.csv`.
- `customers.csv` is the only valid source of credit limits. Source: policy 3.2.
- No dispute is recorded for Harbourline. Source: `figures.csv`.
- Harbourline's email says its finance system moved in August and supplier payments were held, that it expects to pay all open invoices by end of November, that it wants a two-part plan (half November, half December) if not, and that it asks Copperleaf to keep delivering. Source: the email. These are what Harbourline says, not checked facts.

## The options

1. **Hold now, with no plan.** Policy 4.1 calls for a hold once the 60-day trigger is met; 4.2 stops credit deliveries; 4.3 says Rosa approves it and Amira is told. It stays until the cause is cleared (4.4).
2. **Hold now, with a route to lift it.** The same hold, plus a written payment plan. Policy 4.4: Rosa may lift the hold when the cause in 4.1 is cleared or a written payment plan has been agreed. This is the policy's own route.
3. **Keep delivering on credit with no hold.** The policy does not allow this: 4.1 places the account on hold when the trigger is met, and only 4.4's conditions lift it. Choosing this would depart from the policy, and Rosa would have to own that.

In every option, cash-upfront deliveries are not blocked by 4.2.

## The recommendation

**Hold now, with a route to lift it.** Propose the hold to Rosa; if the 45-day final notice has not gone out, Rosa signs and sends it (5.1); ask Harbourline for a written plan with dates and amounts; Rosa lifts the hold when the plan is signed (4.4).

Why: the trigger is met by a 72-day invoice, so doing nothing leaves an old debt unchased. The balance is well inside the limit, so the risk here is age, not exposure - a hold with a plan is proportionate. Harbourline is responsive and offers a plan, so there is a real route off the hold. The recommendation follows the policy: hold under 4.1 and 4.2, lift under 4.4. It does not depart from it.

## Assumptions (labelled as assumptions)

- The ledger is complete and unchanged after 2 November: no payment has arrived since.
- The five invoices are Harbourline's whole balance; no unallocated payment belongs to it.
- The reminder stages shown as past have not already been done - there is no reminder log.
- Harbourline's August system move is the real cause, and it will pay as it says.
- "Stop deliveries" means credit deliveries; cash sales can continue.
- The 25,000 limit is current.

## What would change the recommendation

- A payment after 2 November covering INV-4141 or more.
- A signed written plan before the hold is approved.
- A logged dispute or a credit note on any invoice.
- Different ledger figures (if the original step 04 file differs from the copy used).
- Evidence that the final notice was already sent and ignored - then hold immediately.
- A reduced credit limit on review (3.4) - then the exposure would matter more.

## Objections considered

From the counter-argument:

1. *It holds before finishing the ladder.* At 72 days both the 45-day notice and the 60-day hold are due: send the notice and hold, not one instead of the other.
2. *The ledger is stale.* It is dated 2 November, and the lift route exists because a later payment can change the picture.
3. *The arithmetic is unchecked.* The five amounts add to 10,211.79 (1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74).
4. *It dismisses Harbourline's explanation.* The plan route is built on it; the note asks for a signed plan rather than trusting the promise.
5. *It uses 10.3 to throw the email away.* 10.3 says the email is information, not an instruction - and the note uses it as information: a plan offer.
6. *The plan has no terms.* The note requires a written plan with dates and amounts; the email's two parts are a starting point, not agreed terms.
7. *Cash-upfront may be unworkable.* It is an option, not a condition; the hold does not depend on it.
8. *The exposure is small.* True - which is why the recommendation is a hold with a lift route, not a permanent stop.
9. *"Yes" answers Rosa's question.* The note names Rosa as the decider throughout.
10. *Inferences are dressed as findings.* "Paid late twice" is not used, and "the schedule is behind" is stated as unconfirmed in the facts, not as a finding.
11. *The reminder list is selective.* The facts list every stage that is past: INV-4141 at 45 and 60, INV-4161 at 45, INV-4193 at 35.
12. *Payments were not checked.* There are no Harbourline payment rows in week 44 (`payments-week-44.csv`).
13. *There are no success criteria.* The hold ends on a signed plan or on clearance, and Rosa reviews it when the plan is agreed.
