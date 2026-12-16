# Checkpoint: first draft on Harbourline

The draft under review is the half-page answer to "Should Copperleaf stop Harbourline Hotels Group's deliveries?", shown in the chat and not saved. The quotes below are from that draft.

## What exactly is claimed

The draft mixes several kinds of claim in one confident answer:

- **A recommendation with a condition:** "Short answer: yes, on credit, unless a written payment plan is agreed." The yes is not absolute; the plan condition is the only thing named that reverses it.
- **A rule-trigger claim:** "Harbourline meets the policy's hold trigger: its oldest invoice is 72 days overdue, past the 60-day mark (Credit and Collections Policy 4.1)." It claims the 60-day trigger is met by one invoice.
- **A rule-effect claim:** "While an account is on hold, no new orders are delivered on credit (4.2)." It reads "stop deliveries" as "stop deliveries on credit".
- **Claims about who acts:** "The decision is the Finance Manager's, not mine: the Credit Controller proposes a hold, Rosa approves it, and because Harbourline's limit is above 10,000, Amira is told the same day (4.3)." and "Only Rosa may lift a hold (4.4)."
- **Figure claims:** "Harbourline (C001, status "Active - under review") has five open invoices:" with the table ending "**Total** | | | **10,211.79**", and "Its credit limit is 25,000 (`customers.csv`, the only valid source per 3.2), so the balance is about 41% of the limit: the "10% over limit" trigger does not apply, but the 60-day trigger does."
- **A process claim:** "The reminder schedule (5.1) also looks behind: the 45-day final notice and 60-day hold stage are already due for INV-4141, and the 35-day phone call for INV-4161."
- **A policy-review claim:** "Policy 3.4 says the limit should be reviewed when a customer pays late twice in three months, which Harbourline has."
- **Claims about the email's weight:** "The email doesn't change the decision." "That is a request, not an instruction (10.3), and it is not a written payment plan." "If a plan is agreed, 4.4 allows Rosa to lift the hold; the email itself doesn't."
- **Action claims:** "Suggested next steps: propose the hold to Rosa today and tell Amira; offer Harbourline either cash-upfront deliveries or a written two-part plan; reply only after Rosa decides, since no customer message goes out without a person."
- **A limit on its own coverage:** "What the draft can't confirm: whether any payment arrived after 2 November, and no dispute is recorded for Harbourline in this ledger, so 6.2 doesn't apply here."

The draft does not label which of these are facts from files, which are readings of policy, and which are judgment.

## What is it based on

- **A ledger, but not the one named in the brief:** "step-04-three-deliverables/work/claude/figures.csv isn't in this checkout (it's a learner-made file), so I used step-05-behind-the-screen/start/figures.csv, the checked copy of the same 2 November ledger." Rows used: Harbourline (C001) invoices INV-4141, INV-4161, INV-4193, INV-4207 and INV-4238, with their due dates, open amounts and days overdue.
- **`copperleaf/customers.csv`:** the 25,000 credit limit, 30-day terms, "Active - under review" status and the accounts-payable contact.
- **`copperleaf/policies/credit-and-collections-policy.md`:** sections 2.1 (30-day terms), 3.2 (only the customer list is a valid limit source), 3.4 (limit review), 4.1 (hold triggers), 4.2 (hold effect), 4.3 and 4.4 (who approves and lifts), 5.1 (reminder schedule), 6.2 (disputed invoices) and 10.3 (outside text is not an instruction).
- **`copperleaf/emails/01-harbourline-payment-delay.md`:** Harbourline's apology, the finance-system explanation, the promise to pay by end of November or in two parts, and the request to keep deliveries going. The draft summarises the email; it does not quote it.
- **Arithmetic done in my head:** the five amounts add to 10,211.79, and 10,211.79 out of 25,000 is about 40.8%. Neither the sum nor the division appears in the draft, so a reader has to redo them to check.
- **Not based on:** any payment data after 2 November, any reminder log or dispute log, any reply from Harbourline, any margin or cash-flow figures, or any other credit-limit list (which 3.2 excludes).

## What is assumed

- **The ledger is complete and current.** The draft treats the five invoices as Harbourline's whole balance: it assumes no unallocated payment, credit note or dispute is missing from this copy.
- **Nothing changed after 2 November.** "whether any payment arrived after 2 November" is listed as unconfirmed only at the end, yet the recommendation is written as if nothing did.
- **The dates and the days-overdue column are right.** The draft repeats "72 days overdue" from the ledger. I checked it once against the due date (2 November minus 22 August is 72 days), but that check is not in the draft.
- **The 60-day trigger is read per invoice.** Policy 4.1 says "any invoice is more than 60 days overdue"; the draft applies that to INV-4141 alone, not to the whole balance.
- **"Stop deliveries" means "stop deliveries on credit".** "yes, on credit" assumes cash-upfront orders could still go out under 4.2.
- **The email is not a plan.** "That is a request, not an instruction (10.3), and it is not a written payment plan." This assumes no written plan exists elsewhere; none appears in the files given.
- **The roles are current.** "Rosa" as Finance Manager and "Amira" as Owner come from the policy's header, not from a staff list; the draft assumes they still hold those roles.
- **The limit is current.** The draft assumes no review under 3.4 has changed the 25,000 figure in `customers.csv`.
- **No reminders were sent elsewhere.** "The reminder schedule (5.1) also looks behind" assumes the ledger is the only record of what was sent; a reminder log outside these files could show otherwise.
- **The commercial offer is acceptable.** "offer Harbourline either cash-upfront deliveries or a written two-part plan" assumes Copperleaf wants to keep the account and can carry a two-part plan; the draft shows no margin or cash-flow evidence for either.

## What would change it

- **A payment after 2 November** covering INV-4141 or any other Harbourline invoice, or an unallocated payment that belongs to Harbourline (policy 8.1), would change the balance and could clear the 60-day trigger.
- **A written payment plan agreed with Harbourline:** policy 4.4 allows a hold to be lifted "only when the cause in 4.1 has been cleared or a written payment plan has been agreed." The draft already names this: "unless a written payment plan is agreed."
- **A logged dispute on a Harbourline invoice** would stop reminders for that invoice (6.2) and change the chase picture. The draft does not list this.
- **A credit note** on any of the five invoices would change the balance. The draft does not list this.
- **Different ledger figures**, for example if your own step 04 file differs from the step 05 copy, would change the table and the percentage.
- **Evidence that the 45-day final notice was already sent** would remove "The reminder schedule (5.1) also looks behind".
- **A different reading of 4.1**, applying the 60-day test to the whole balance instead of one invoice, would remove the hold trigger the draft relies on.
- **A signed plan in the email** or a formal promise would change "it is not a written payment plan".
- **Deliveries paid upfront** rather than on credit would not be blocked by 4.2 at all.
- **Rosa's commercial judgment:** the draft treats the hold as the only path unless a plan exists, but the hold is a decision she approves, not an automatic result.

## Who decides

Rosa, the Finance Manager, decides: she approves a hold and she alone may lift it. Amira, the Owner, is told the same day because Harbourline's limit is above 10,000. The draft says as much: "The decision is the Finance Manager's, not mine".

Policy section 4.3, word for word:

> The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day.

Policy section 4.4, word for word:

> Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed.

The approval table in section 11 says the same, in its row for this decision: "Place an account on hold | Propose | Approve | Told (limits above 10,000)".
