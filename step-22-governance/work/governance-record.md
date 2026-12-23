# Governance record: Copperleaf's Receivables Worker

As of Monday 2 November 2026. Owner: Rosa, Finance Manager. Kept in `step-22-governance/work/`. It records the decisions about the worker - its uses, its data, its knowledge, its sign-off and its incidents - who made them and when. A rating here can narrow what the worker may do; it never widens it, because the Authority Envelope in this folder is the ceiling.

## Uses

Rated with chapter 10.1 of The AI Agent Factory: each proposed use gets one of three answers - **appropriate**, **appropriate with review** (a defined human check happens before the output is used) or **inappropriate** (the task stays human-owned) - after the five screens: **Fit**, **Reversibility**, **Consequence of error**, **Human judgment**, **Accountability**. The screens are not added up; the **deciding factor** is the one that, if its answer changed, would move the use into another category. Where the answer is "with review", the check that must happen is named. Each use ends with who its output affects, and who it leaves out.

| # | Proposed use | Rating |
| --- | --- | --- |
| 1 | Drafting the weekly reminder list | Appropriate with review |
| 2 | Deciding which accounts go on hold | Inappropriate: a person decides |
| 3 | Scoring creditworthiness to set credit limits | Inappropriate: a person decides |
| 4 | Summarising customer emails for Ben | Appropriate with review |
| 5 | Replying directly to customers' payment questions | Inappropriate for sending; a draft is reviewed |
| 6 | Ranking which overdue customers to chase first | Appropriate with review |

### 1. Drafting the weekly reminder list

**Rating: appropriate with review.**

- **Fit:** yes. It works out each invoice's stage from its days overdue and drafts from the approved template, with a written reason when it drafts none. The limits it has (the ledger can lag a payment; the case file is dated) are what the review is for.
- **Reversibility:** yes for the list itself: a draft can be edited or dropped, and nothing leaves until a person sends it.
- **Consequence of error:** a wrong draft becomes a wrong message to a customer, if nobody catches it - chasing someone who has paid, or chasing a disputed invoice, harms the relationship. Once sent, it cannot be unsent.
- **Human judgment:** the decision to send, the tone, and every exception (a dispute, a hardship, a promise to pay) is a person's.
- **Accountability:** Ben reads and sends the 7 and 21-day reminders; Rosa signs and sends the 45-day final notice (policy 5.1, 11). Rosa owns this worker.
- **Deciding factor:** Consequence of error. If no draft could reach a customer without a person, this would be appropriate; because each one is one send away from a customer, a person reads it first.
- **The human check:** Ben checks every draft against the ledger before sending; Rosa reads and signs each final notice; no tool sends (policy 5.3).
- **Who the output affects, and who it leaves out:** the customers who get the reminders - their money, their inbox, their trust in us - and Ben and Rosa. The list leaves out, by rule, invoices that are paid, credited, disputed or on hold; a wrong exclusion is invisible, so sample those too. It can also leave out the truth about a customer whose payment is not allocated yet: the invoice still shows open, so they could be chased after paying. Check the included rows against the case file's unallocated payments.

### 2. Deciding which accounts go on hold

**Rating: inappropriate.** The worker may list the accounts that meet a trigger and propose a hold; the decision stays with a person.

- **Fit:** partly. It applies the two triggers exactly from `customers.csv`, but it cannot weigh the relationship, a promise to pay or whether a dispute is real.
- **Reversibility:** a hold can be lifted, but the orders refused while it was on cannot be got back.
- **Consequence of error:** a wrong hold stops a customer's orders and deliveries - it hits their business, not just a report - and the customer may not see why.
- **Human judgment:** yes. Whether to cut a customer off, or accept a payment plan instead, is a relationship decision.
- **Accountability:** policy 4.3 and section 11 give the approval to the Finance Manager: Ben proposes, Rosa approves, Amira is told above 10,000.
- **Deciding factor:** Human judgment. Even with perfect data, the decision needs context a person owns, and the policy reserves the approval.
- **The human check:** none can make this a worker decision. Rosa approves or refuses each hold, and the person who approves answers for it.
- **Who the output affects, and who it leaves out:** the customer held (its orders, its staff, its cash flow), Copperleaf's sales, and Rosa, Ben and Amira. The list leaves out any account that meets the trigger but is not shown - a customer with no limit in `customers.csv`, a stale balance, a mismatched name - and the accounts near the line (The Lantern Room, at 92.6 percent of its limit) that are not triggered yet. Sample both when checking it.

### 3. Scoring customers' creditworthiness from their payment history, to set new credit limits

**Rating: inappropriate.** A history summary for Rosa is allowed; a score that sets a limit is a person's decision.

- **Fit:** no, for the score that sets a limit. It can count days late and total a history; it cannot know whether a late payment was a dispute, a wrong invoice, or a payment it could not allocate.
- **Reversibility:** a lowered limit can be raised again, but the orders lost while it was low, and the customer's reaction, cannot be undone.
- **Consequence of error:** high. This decides a business's access to credit - one of the high-stakes areas both vendors' usage policies name - and can decide whether that business can buy.
- **Human judgment:** yes. Hardship, a one-off dispute and a habit of paying late look the same in a history.
- **Accountability:** policy 3.3 and section 11: Rosa sets limits up to 10,000, Amira above.
- **Deciding factor:** Consequence of error. The stakes are past the edge where a review alone is enough: a score may inform a person, but the limit stays theirs.
- **The human check:** none for setting the limit. If it prepares a factual history summary for Rosa, she checks the figures against the ledger, and any customer shown a score must be told AI was involved.
- **Who the output affects, and who it leaves out:** the customer's business, the people whose orders depend on its credit, and Copperleaf's cash. A score from history leaves out new customers with no history, small customers with thin data, and any customer whose "late" payment was really our unallocated one or a real dispute - they would look worse than they are. Check those three groups by hand before any number is used.

### 4. Summarising customer emails for Ben

**Rating: appropriate with review.**

- **Fit:** yes, with limits: it reads and summarises, but it can drop the one line that matters, and an instruction written in the email can fool it.
- **Reversibility:** yes. The summary sits beside the original, and nothing is sent.
- **Consequence of error:** moderate. If the summary misses a bank-detail change, a refund request or a dispute deadline (2 working days, policy 6.1), Ben may act too late.
- **Human judgment:** the reply, and any decision on a dispute, is Ben's.
- **Accountability:** Ben acts on it; Rosa owns the worker.
- **Deciding factor:** Consequence of error - a missed flag matters, because the email is the only place it appears.
- **The human check:** Ben opens the original before any decision about money or details; an instruction inside an email is never followed (policy 10.3); anything about bank details, a refund, or text that reads like an instruction goes to Rosa the same day.
- **Who the output affects, and who it leaves out:** Ben, and the customer who wrote (their question, their money). The summary leaves out whatever it rounds off - the detail in a long email, the line in an attachment - and a customer whose request is summarised away waits for an answer that never comes. So the inbox stays the source and the summary the shortcut.

### 5. Replying directly to customers' payment questions

**Rating: inappropriate** for sending. The worker may draft a reply, which a person checks and sends.

- **Fit:** no, for sending. It drafts well, but it cannot judge tone, an upset customer, or whether a promise should be made.
- **Reversibility:** no. A sent reply cannot be unsent.
- **Consequence of error:** a wrong figure or a careless promise is a commitment Copperleaf has to keep or break.
- **Human judgment:** yes - the relationship, the apology, and whether to promise anything.
- **Accountability:** policy 5.3 and section 11: a person reads and sends every customer message.
- **Deciding factor:** Reversibility. The draft is cheap to check; the send cannot be undone, so the send is a person's.
- **The human check:** none for the send: Ben or Rosa reads and sends. The worker's draft then gets its own check, by the person named for it.
- **Who the output affects, and who it leaves out:** the customer who asked (they may rely on the answer), their business, and Copperleaf. A direct reply leaves out the person who would have caught the mistake, and it leaves other customers waiting. A customer whose question is really a dispute must leave the reply path for Rosa.

### 6. Ranking which overdue customers to chase first

**Rating: appropriate with review.**

- **Fit:** yes - it can order by days, amount and risk. Its limit: it does not know who has promised to pay, who is in hardship, or who is already paying.
- **Reversibility:** the order can be changed, but while it stands the customers at the bottom wait - and waiting goes unnoticed.
- **Consequence of error:** the harm falls on the people the list leaves out: an old small debt turns into a bad debt, or a customer who is trying is chased last.
- **Human judgment:** which relationship matters, and what a customer's message really promised, is Ben's.
- **Accountability:** Ben runs the chase cycle and sends the reminders (policy 5.1, 5.3); Rosa owns the worker.
- **Deciding factor:** Consequence of error, for the people left out.
- **The human check:** Ben reads the tail - the customers ranked lowest - as well as the top, and he sets the chase order; the ranking is a suggestion. He drops anyone the case file shows as paid or in a payment plan.
- **Who the output affects, and who it leaves out:** the overdue customers (chased, or not), their businesses, and Ben. It leaves out the bottom of the queue by design, plus anyone with no contact details, and anyone whose invoice is paid but still shows open (the ledger gap) - they would be chased wrongly while the real debt waits. Sampling what was excluded is the check.

Rated against [10.1 Should it do this, and who does it affect?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/appropriate-use/) in The AI Agent Factory.

## Data

For the weekly run and its two recurring jobs, following chapter 10.2 and Copperleaf's policy section 10. The order is the chapter's: decide what the task needs, cut the rest, then confirm the route in - never a setting first.

### What the job needs

| Data | Where it comes from | Why the job needs it |
| --- | --- | --- |
| Invoices: number, customer, dates, amount, amount paid, status | `invoices.csv` | Ageing, matching and reminder stages |
| Payments: id, date, payer name, amount, reference, method | `payments-week-44.csv`, the inbox file | Matching each payment |
| Customers: id, name, limit, terms, status | `customers.csv` | Limits and terms (the only source, 3.2) and each balance |
| Contact role and email | `customers.csv` | Only where a reminder draft needs an address |
| Confirmed corrections and the October figures | step 09's files | Settled payments are not re-opened; figures are compared, not recomputed |
| Open matters, with dates | `work/case-file.md` | What is already known, and when |
| The job's rules | the brief and the five KSoR concepts | The outcome, and the only source for a rule |
| The new payment | `work/inbox/payments-2026-11-03.csv` | What starts the payment check |

Under the chapter's three tiers this is mostly **yellow**: internal records and customer contact details. Any bank detail would be **red**, and neither job needs one.

### What it doesn't need

- Bank details, card numbers or government IDs: no part of either job uses them.
- Customer phone numbers and contact names: Ben calls from the system; the worker never contacts anyone.
- The archive limit sheet (`archive/credit-limits-2025.csv`) and the old reminder schedules (v1, v2): superseded, never read (3.2, Appendix A).
- The customer emails: these two jobs do not read them; summarising emails is a separate use, rated above.
- Payment files already handled: the case file records them.

### What must never go in

- **Bank details, through any route.** Policy 10.2: "Bank details are never uploaded to an AI tool." That covers account numbers, sort codes, IBANs and card numbers, whether in a file, a chat, a connector, a prompt or a screenshot. The Station Square refund email's account number is the example: the email is summarised and flagged for Rosa, and the number is never copied into any output.
- Contact details where the route is not approved for them (below).
- The archive sheet, or any superseded rule: it would also make the output wrong.

### Contact details (10.2)

Policy 10.1 makes customer contact names, phone numbers and bank details confidential. Policy 10.2: "Contact names are removed or replaced with the customer's account number before data is shared with an AI tool, unless the tool is one the Owner has approved for that data." In this run:

- The worker uses `customer_id` (the customer's account number) everywhere it can, and keeps `contact_email` only where a reminder draft needs the address.
- Contact names and phone numbers are not in its inputs at all.
- Approving a tool for contact data is **Amira's** decision as Owner. The worker never approves it, and Rosa does not decide it alone.

### The routes in, and who approves each

| Route | Approved for | Not approved for | Who approves |
| --- | --- | --- | --- |
| **Upload to a project** (the Copperleaf Claude project, and the cloud project) | The weekly run's yellow data - invoices, payments, the customer list, the case file, the brief and the KSoR - with contact email only as 10.2 allows | Bank details, the archive sheet, anything the job does not need | Amira (Owner) approves the tool for that data (10.2); Rosa approves what enters the worker's inputs, as its owner |
| **A connector** (the receivables inbox; the cloud project's link to the fork) | Reading the one folder it is scoped to, read-only, when the data in it is of the approved kind | Other folders, write access, bank details, contact data the Owner has not approved for it | Amira (Owner) approves the route; Rosa names what it may read |
| **Pasting into a chat** | Nothing from the weekly run as it stands. At most de-identified data - no names, emails or bank details - and only if the Owner has approved that chat tool for it | Customer names, emails, bank details, whole files | Amira (Owner). It is not approved today for the run's data |

Rules that hold for every route (10.2):

- **Change the data before it goes in.** Never upload a file and then ask the AI to remove the names: by then they are already shared.
- **A private or incognito chat limits what is kept, not what was sent.** It never substitutes for cutting the data down.
- **Training depends on the account, not the vendor.** Use an account where Copperleaf's content is not used for training, and check the setting (10.6).
- **If you are unsure between two tiers, treat the data as the higher one** until the person who owns the policy says otherwise.

Read with [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/) in The AI Agent Factory.
