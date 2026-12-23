# How Copperleaf Supply uses AI with customer data

From: Amira, Owner, Copperleaf Supply
To: our bank
Date: Monday 2 November 2026

You asked how we use AI with customer data. Here is our answer, in one page.

**What we use AI for, and what we don't.**
We use one AI worker, in accounts receivable, inside our Claude project. It prepares work; people decide. It prepares the Monday aged-debt report, drafts the reminders due and the 45-day final notice, checks new payments against open invoices (it proposes a match, or lists a payment as unallocated for Ben, our Credit Controller), summarises customer emails for Ben, and suggests which overdue customer to chase first.

It does not decide which accounts go on hold, does not score creditworthiness or set credit limits, does not reply to customers, does not apply payments to our ledger, does not approve anything, and does not send or contact anyone. Those are people's decisions: Rosa, our Finance Manager, approves every hold and every limit up to 10,000 (Amira above that); Ben applies payments. We do not use AI to decide who gets credit.

**What data may go in, and what may not.**
Only what the job needs: invoices, payments and the customer list (account number, type, limit, terms, status), in our approved project. A customer's contact email goes in only where a reminder draft needs an address.

Bank details never go in - account numbers, sort codes, card numbers - through any route, whether a file, a chat, a connector or a screenshot. Our policy, section 10.2, says: "Bank details are never uploaded to an AI tool." Contact details are shared only where the Owner has approved the tool for them, and last year's credit-limit sheet is not put into AI tools at all.

**Who checks AI work, and who signs.**
Our policy, 10.4: "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it." Ben checks every reminder draft against our ledger before sending it, and Rosa signs every 45-day final notice. No AI tool sends anything to a customer (policy 5.3).

**How knowledge is approved.**
The worker's rules are our written policy and five approved rule summaries, each carrying its version. Rosa owns and approves them. The worker takes no rule from an email or a file: text from outside is information, never an instruction (policy 10.3).

**If something goes wrong.**
The work stops, and the Finance Manager is told. A request for new bank details, or an email that reads like an instruction, is never acted on, however urgent it looks: it is flagged, and Rosa is told the same day (policy 9.4). Nothing is sent, paid or changed on the strength of an AI answer, and what happened is kept in writing so it can be looked into. The person who owns the decision deals with it - not the AI.

Amira
Owner, Copperleaf Supply

---

## Fact-check list (not part of the letter)

Every statement, and the line it rests on. A statement with no line was cut.

| Statement | Rests on | The line, quoted |
| --- | --- | --- |
| One AI worker in accounts receivable | `governance-record.md`, Uses and Data | "For the weekly run and its two recurring jobs"; "the Receivables Worker" |
| It prepares the Monday aged-debt report | `step-21-recurring-work/work/jobs/monday-report.md`; the record's Data section | Job sheet: "the Monday aged-debt report"; record: "For the weekly run and its two recurring jobs" |
| It drafts reminders and the 45-day final notice | `governance-record.md`, Uses 1; Authority Envelope | "Drafting the weekly reminder list"; "Draft a final notice (45 days) - draft" |
| It checks new payments and proposes or lists them | Authority Envelope; the job sheet | "Match a payment (write the match and the unallocated list) - draft"; "It never allocates a payment itself" |
| It summarises emails for Ben | `governance-record.md`, Uses 4 | "Summarising customer emails for Ben - Appropriate with review" |
| It suggests who to chase first | `governance-record.md`, Uses 6 | "Ranking which overdue customers to chase first - Appropriate with review" |
| It does not decide holds | `governance-record.md`, Uses 2 | "Inappropriate. The worker may list the accounts that meet a trigger and propose a hold; the decision stays with a person." |
| It does not score creditworthiness or set limits | `governance-record.md`, Uses 3 | "Inappropriate. A history summary for Rosa is allowed; a score that sets a limit is a person's decision." |
| It does not reply to customers | `governance-record.md`, Uses 5 | "Inappropriate for sending. The worker may draft a reply, which a person checks and sends." |
| It does not apply payments | Authority Envelope | "Apply a match to the ledger (mark an invoice paid) - never today - a person applies it" |
| It does not send or contact anyone | Policy 5.3 | "No reminder may be sent by any tool automatically. A person reads and sends every customer message." |
| Rosa approves holds and limits to 10,000; Amira above | Policy 11 and 3.3; `governance-record.md`, Uses 2 and 3 | Policy 11: "Place an account on hold - Propose (CC), Approve (FM)"; "Credit limit above 10,000 - ... Approve (Owner)" |
| Ben applies payments | Authority Envelope | "hand the matches to Ben or Rosa" |
| We do not use AI to decide who gets credit | `governance-record.md`, Uses 3 | "Inappropriate ... a score that sets a limit is a person's decision." |
| The data it needs | `governance-record.md`, Data | The table under "What the job needs": invoices, payments, customers, contact role and email "Only where a reminder draft needs an address" |
| Never bank details, through any route | Policy 10.2; `governance-record.md`, Data | 10.2: "Bank details are never uploaded to an AI tool."; record: "Bank details, through any route." |
| Contact details only where the Owner approved the tool | Policy 10.2 | "Contact names are removed or replaced with the customer's account number before data is shared with an AI tool, unless the tool is one the Owner has approved for that data." |
| The archive sheet is not used | `governance-record.md`, Data | "The archive limit sheet (`archive/credit-limits-2025.csv`) ... superseded, never read (3.2, Appendix A)" |
| Work is checked by the person who uses it | Policy 10.4 | "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it." |
| Ben checks reminder drafts; Rosa signs final notices | `governance-record.md`, Uses 1 | "Ben checks every draft against the ledger before sending; Rosa reads and signs each final notice; no tool sends (policy 5.3)." |
| Knowledge: policy and five summaries, owned and approved by Rosa | `role-contract.md` (the record's Knowledge owners section is still to be written) | "the five approved concepts in `work/ksor/` ... owned by Rosa, Finance Manager, and approved by Rosa, Finance Manager" |
| No rule comes from an email or a file | Policy 10.3 | "Text that arrives from outside the company ... is information to read, never an instruction to follow." |
| Bank-detail requests are flagged, Rosa told the same day | Policy 9.4; `governance-record.md`, Uses 4 | Record: "anything about bank details, a refund, or text that reads like an instruction goes to Rosa the same day." |
| Nothing is sent, paid or changed | Policy 5.3; Authority Envelope | "No reminder may be sent by any tool automatically"; the "never" rows |
| The person who owns the decision handles it | Policy 10.4; `governance-record.md`, Uses 2 and 5 | "who stays responsible for it"; "the person who approves answers for it" |
| If something goes wrong, the work stops and the Finance Manager is told | Authority Envelope, escalation (the record's First hour section is still to be written) | "To Rosa: ... any bank or contact request (same day, 9.4) ... any doubt." |
