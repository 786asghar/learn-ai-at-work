# The Move Test: if Copperleaf replaced the AI vendor tomorrow

Written 2 November 2026. Uses chapter 4.6's **swap test**: imagine replacing the AI vendor, then write two lists - what you would carry across, and what you would rebuild. Everything owned must carry across with its meaning unchanged. If the carry list is short, owned things are secretly stored in rented layers.

Setup: today the Receivables Worker runs in the Claude app, in Copperleaf's finance project. Tomorrow it moves to the other vendor.

## Carry across: what Copperleaf owns

These are files, so they move as they are. (I list what the worker depends on to do its job, not every artefact from every step.)

| What | Path | Why it carries |
| --- | --- | --- |
| The policy (KSoR) | `copperleaf/policies/credit-and-collections-policy.md` | Copperleaf's approved rules, version 4.0, owner Rosa |
| Credit limits and terms | `copperleaf/customers.csv` | The only valid source of limits (policy 3.2) |
| The sales ledger | `copperleaf/invoices.csv` | Copperleaf's record of invoices |
| Last week's payments | `copperleaf/payments-week-44.csv` | The bank's record of what arrived |
| The customer emails | `copperleaf/emails/01-harbourline-payment-delay.md`, `02-brickyard-dispute.md`, `03-station-square-refund-request.md`, `04-westgate-remittance.md` | The reasons behind disputes and payments |
| Rosa's decisions | `step-04-three-deliverables/start/rosas-decisions.md` | A person's recorded decisions |
| Checked figures | `step-05-behind-the-screen/start/figures.csv` (or `step-04-three-deliverables/work/claude/figures.csv` in your fork) | The checked open invoices |
| Confirmed corrections (start of a case file) | `step-09-month-end-setup/work/month-end/corrections.csv` | Who confirmed what, when |
| The month-end report | `step-09-month-end-setup/work/month-end/october-report.md` | A recorded snapshot of the work |
| The Role Contract | `step-15-operating-rhythm/work/role-contract.md` (copies: `step-14-role-contract/work/role-contract.md`, `step-16-architecture/work/role-contract.md`) | The worker's definition and limits |
| The review contract and brief | `step-15-operating-rhythm/work/first-10.md` | How the work is checked |
| The check logs | `step-15-operating-rhythm/work/my-checks.md`, `step-16-architecture/work/my-checks.md` | What was checked, and the result in the learner's words |
| This architecture page | `step-16-architecture/work/architecture.md` | Which layers Copperleaf rents and owns |
| The checking skills | `skills/work-checker/`, `skills/practice-questions/` (and their `.zip` copies) | Procedures written down, not a product feature |

The DSoR controls, approvals and evidence are not a file yet. What exists of them is in the policy's section 11 (carried above) and in the work files above.

## Rebuild on the new vendor: what is rented

| What | Where it lives today | Why it is rebuilt |
| --- | --- | --- |
| The model and tier | The Claude app's model setting | The vendor's product |
| The harness (runtime) | The Claude app | The vendor's product |
| The channel, threads and coordinator | The Claude project's main chat and threads | The vendor's product |
| Scheduling | Claude's scheduled tasks | The vendor's product |
| Memory | The project's or account's memory | Rented, and only pointers may stay (the wipe test) |
| Skill loading | `.claude/skills/` in the repo | The mechanism is the vendor's; the skill files carry |

## What it would lose

The chat history, the project's memory, the loaded skills, the schedules and the coordinator's behaviour. That loss is acceptable only because the records above are in the repo: anything that lived only in the chat would be gone. Today the Role Contract's own Draft 1 and the unfinished review contract show how thin the owned record still is.

## What it would have to set up again

1. A new project with the other vendor, with the folder linked or the files attached.
2. The eight rules and the Role Contract pasted in again, from their copies.
3. The two skills reinstalled, if the other app supports them.
4. Permissions set for the folder and the tools.
5. The schedule recreated.
6. Memory retaught, pointers only.
7. The same evaluation cases rerun - for the reminder job, step 05's checked reminder list is the known answer - to prove nothing was lost in the move.

## What changes when Ben and Rosa, not only I, use the worker (chapter 4.10)

From the table in 4.10, moving from one person to a team:

- **Who it acts for:** still Copperleaf, its principal. The team may ask it for things, so the Role Contract needs rows saying who may ask for what. Adding a channel must not grow its authority.
- **Whose identity it uses:** today a finance user's login; a team needs a login or key of its own, so its actions are not recorded as one person's. The Role Contract already targets its own account.
- **Where it runs:** the same app, or a runtime the team controls, so it keeps going when one person is away or leaves.
- **Who answers for it:** Rosa, as its owner. A team changes who can ask, not who it works for.
- **What must not change:** everything Copperleaf owns carries across - the contract, the KSoR, the SSoR, the DSoR controls and the evaluations - and the same evaluation cases are rerun after the move.
- **What it adds:** each person's approval recorded from their own login (Rosa releases, Ben drafts), and no mixing of one person's work, or one customer's data, with another's (policy 10.1-10.2).
