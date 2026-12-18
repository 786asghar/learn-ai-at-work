# The Receivables Worker's Architecture in One Picture

Written 2 November 2026 for Copperleaf Supply. Sources: chapter 4.1 of *The AI Agent Factory* (six layers, six verbs) and the Role Contract, Draft 1.

The six layers, one job each. Above them sits the **human principal** (Rosa, and Copperleaf's finance team), who owns the first 10 and the final 10 percent of every task. Below the governed door sit **Copperleaf's own systems** (the ledger, the bank, the customer records), which stay the authority on their data.

| Layer | Verb | What it is today | Where it lives | Rented or owned |
| --- | --- | --- | --- | --- |
| Channels | connect | Where people and systems reach the worker: today, Copperleaf's finance team reaches the Receivables Worker through the Claude project's main chat and the threads it coordinates there. | The Claude app (Claude Desktop or claude.ai) → Copperleaf's finance project → its main chat and threads. | Rented from Anthropic. |
| Runtime | executes | The harness that reasons and acts: Claude, the recommended default model at default effort (chosen 2 November 2026), working inside the project under its eight rules. | The same app and project; the model and effort are the project's setting, recorded in the Role Contract's Runtime needs. It has no folder of its own. | Rented from Anthropic. |
| Memory | remembers | Continuity - preferences, experience and where to look - never rules or facts. Allowed: how each customer's bank names its payments, each customer's recurring issues, and pointers such as "limits change: check the customer list". Not allowed: bank details or card numbers, one customer's details carried into another's work (policy 10.1-10.2), or any limit, term, balance or approval kept only in memory. Today the worker holds no continuity of its own: each run rebuilds from its work folders. What each app remembers of Copperleaf now is the account's or project's memory (Claude's project memory; ChatGPT's, if you repeated work there), and I cannot inspect either from this folder. | In the Claude app: the project's or account's memory, if switched on. In ChatGPT: the account's memory, if used. The rules: `step-15-operating-rhythm/work/role-contract.md`, Memory line. What the worker rebuilds from: the step's `work/` folders. | On the line between rented and owned: the mechanism is rented from the app; the content must be Copperleaf's, kept in its own records. |
| KSoR (approved knowledge) | knows | Copperleaf's approved rules: the Credit and Collections Policy, version 4.0 - one approved copy, owner Rosa, approved by Amira on 20 February 2026 - together with the customer list it makes the only valid source of credit limits and terms. Around it sit old copies that must not be applied: the superseded rules in the policy's Appendix A, and the 2025 credit-limit sheet with last year's limits and 45-day terms. The worker's own eight operating rules come from the project instructions, not from Copperleaf's policy. | The policy: `copperleaf/policies/credit-and-collections-policy.md`. Limits and terms: `copperleaf/customers.csv`. Superseded limits and terms: `copperleaf/archive/credit-limits-2025.csv`, and Appendix A of the policy. The eight project rules are copied in `step-14-role-contract/work/role-contract.md`, `step-15-operating-rhythm/work/role-contract.md` and `step-16-architecture/work/role-contract.md`; the live copy is in the Claude project's instructions. | Owned by Copperleaf. |
| SSoR (case files) | tracks | Where a matter stands and how it got there - the story, not the fact. Today there is no one case file per matter: Copperleaf's source files hold the facts, the emails hold the reasons, each step's work files hold pieces, and the chat holds the rest (a transcript is the runtime's, not a case file). `corrections.csv` is the start of one: a row per confirmed decision, with no history of what was tried and failed. | PAY-9037: `copperleaf/payments-week-44.csv`, `step-04-three-deliverables/start/rosas-decisions.md`, `step-09-month-end-setup/work/month-end/corrections.csv`, `step-09-month-end-setup/work/month-end/october-report.md`, `step-01-first-whole-job/work/claude/payment-matches.csv`. INV-4199: `copperleaf/invoices.csv`, `copperleaf/emails/02-brickyard-dispute.md`, `step-05-behind-the-screen/start/figures.csv`, `step-09-month-end-setup/work/month-end/october-report.md`. | Owned by Copperleaf - but not yet built as one case file per matter. |
| DSoR (governed door) | acts | The layer between the worker and Copperleaf's real systems. Today the worker cannot act on a real system at all: it reads files and writes in its own work folders, and every action that matters - sending, approving, changing a record - is done by a person outside it. There is no door with checks: the controls are instructions (draft only; only Rosa releases), the policy's approval table and the app's permission prompts. Of the six checks 4.5 lists, none is enforced by a system: it runs under a finance user's login, no system checks its limits, there is no approval queue tied to a person's login, no duplicate guard and no evidence record per action. | No file holds the door. Its rules: `copperleaf/policies/credit-and-collections-policy.md` (section 11) and the project instructions, copied in `step-14-role-contract/work/role-contract.md`, `step-15-operating-rhythm/work/role-contract.md` and `step-16-architecture/work/role-contract.md`. The only technical gate today: the Claude app's permission setting for tool use. Evidence: the chat transcript and the `work/` files. | Owned by Copperleaf - not yet built. |

**If memory and the policy disagree, the policy wins.** Chapter 4.3: memory is never authoritative. Where the work stands, the case file wins; for current state, Copperleaf's systems win through the governed door. The disagreement is recorded and flagged to the record's owner - Rosa for the policy. The wipe test: if memory were wiped tonight, tomorrow's run must still be correct, only slower.

## KSoR today: one approved copy, and several copies around it

**There is one approved copy, with an owner and a date:** `copperleaf/policies/credit-and-collections-policy.md`, version 4.0, owner Rosa (Finance Manager), approved by Amira (Owner) on 20 February 2026, effective 1 March 2026. It says itself that where it and an older document or email disagree, it wins (1.3).

**Copies and old copies I found:**

1. `copperleaf/customers.csv` - today's credit limits and payment terms; policy 3.2 makes it the only valid source.
2. `copperleaf/archive/credit-limits-2025.csv` - last year's limits and 45-day terms (superseded).
3. The policy's own Appendix A - the superseded rules, kept so nobody applies them.
4. `step-09-month-end-setup/work/month-end/instructions.md` and `step-09-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md` - your month-end procedure, restating policy rules.
5. `step-02-markdown/work/credit-policy-summary.md` and `step-04-second-opinion/work/bank-summary.md` - your earlier written summaries of the policy.
6. The eight project rules: live in the Claude project's instructions, copied in `step-14-role-contract/work/role-contract.md`, `step-15-operating-rhythm/work/role-contract.md` and `step-16-architecture/work/role-contract.md`.

I did not count the bootcamp's own teaching text (step READMEs, class workspaces, `docs/`), which explains the policy rather than being a copy the worker applies.

**One rule, quoted from each copy - when the final notice goes out:**

- Policy 5.1: `| 45 | Final notice, signed by the Finance Manager | Finance Manager |`
- Policy, section 11: `| Final notice (45 days) | Draft | Sign and send | |`
- The month-end instructions: "List open, non-disputed invoices that are **45 or more days overdue**, with the days overdue, as the final-notice stage (policy 5.1: the Finance Manager signs and sends the final notice)."
- The month-end skill: "final notices for Rosa to sign (policy 5.1)"
- Your bank summary: "45 days: final notice, signed and sent by the Finance Manager"

The copies agree: at 45 days, Ben drafts and Rosa signs and sends. The near-copy that disagrees is the archive sheet's **45-day payment terms** - the same number, a different rule - which could make a run treat 45 days as the due date instead of the notice stage.

## SSoR today: no case file per matter

Chapter 4.4's line to keep: "the company's system holds the fact, and the case file holds the story." A case file is one file per matter, each entry checked when it is added, nothing overwritten, and it records but never acts.

**Is there one case file per matter today? No.** The closest is `step-09-month-end-setup/work/month-end/corrections.csv`, and it is only a start: one row per confirmed payment decision (payment, invoice, amount, who, date, note) - no opening date, no entries for what was tried and failed, and nothing at all for an invoice like INV-4199. There is no case file and no dispute log anywhere in the repo.

**PAY-9037 - every file that holds part of its state:**

- `copperleaf/payments-week-44.csv`: the payment as the bank shows it (495.46, reference "OCT STATEMENT").
- `step-01-first-whole-job/work/claude/payment-matches.csv`: "needs a person" - the amount equals INV-4220's open amount, but that is a lead, not a match.
- `step-01-first-whole-job/work/claude/summary-for-rosa.md`: the same, put to Rosa.
- `step-04-three-deliverables/start/rosas-decisions.md`: "until Ben confirms with the customer what it pays".
- `step-09-month-end-setup/work/month-end/corrections.csv`: "Confirmed by phone; pays INV-4220 in full" (Ben, 2 November 2026).
- `step-09-month-end-setup/work/month-end/october-report.md`: still lists it as unallocated in the report.
- The Step 01 to 09 threads, where the phone call was reported: a transcript, not a record.

**INV-4199 - every file that holds part of its state:**

- `copperleaf/invoices.csv`: status `Disputed`.
- `copperleaf/emails/02-brickyard-dispute.md`: the customer's reason (damaged cups, a signed returns note) and its request for a credit note.
- `step-05-behind-the-screen/start/figures.csv`: on its own line, age band `disputed`.
- `step-09-month-end-setup/work/month-end/october-report.md`: "no reminder until it is settled (policy 6.2)".

A worker picking either matter up tomorrow has no single file to read. It must search several, and the one place the latest step may live - the chat - is the one that is not a record.

## DSoR today: a person and some instructions, not a door

Chapter 4.5's rule: "The door never takes the worker's word for anything. It checks for itself."

| Check before an action | In our setup today |
| --- | --- |
| 1. Who is asking? | Nothing: the worker runs under a finance user's login (the Role Contract's target is its own account). |
| 2. Under whose authority? | Instructions only; no system checks the limits. |
| 3. Which rules apply? | The model reads the instructions; the app's permission prompts are the only technical gate. |
| 4. Does a person have to approve? | A person does the action outside the worker; there is no approval queue tied to a person's login. |
| 5. What do the systems show now? | Files only, and they can be stale (invoices.csv is before last week's payments); no access to the ledger, the bank or the sending side. |
| 6. Has this already happened? | Nothing guards a retry. |

**How much of it exists: none of it as a system.** What exists is a strong absence of ability - with no connector to the ledger, the bank or the inbox's sending side, the worker cannot pay or send even if it tried - and that is not the same as a check. The door exists so that a worker *with* the ability is still stopped, and leaves evidence. Today the door is Rosa: a person does every action that matters, and the instructions are what she stands behind. Each action leaves no evidence of its own; the transcript and the files are all there is.
