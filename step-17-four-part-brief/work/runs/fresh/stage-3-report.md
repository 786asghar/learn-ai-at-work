# Stage 3 report: draft the reminders due

Run in `step-17-four-part-brief/work/runs/fresh/`, as of Monday 2 November 2026 (`2026-11-02`).

## Control totals

| | Rows | Total |
| --- | --- | --- |
| Reminders due (overdue 7 days or more) | 12 | 15,384.51 |
| Drafted | 11 | 14,300.45 |
| Not drafted | 1 | 1,084.06 |

Not drafted, by reason: **disputed** 1 (1,084.06). No invoice was left for `paid`, `credited`, `on hold` or `needs a person`.

"Reminders due" counts every overdue invoice whose age has reached the first action (7 days), including the disputed one; policy 5.2 then stops a reminder for it, so due = drafted + not drafted.

## By action

| Action | Rows | Who sends | Total |
| --- | --- | --- | --- |
| 7, friendly reminder | 5 | Credit Controller | 5,995.18 |
| 21, second reminder with statement | 2 | Credit Controller | 2,981.54 |
| 35, phone call | 2 | Credit Controller | 2,793.85 |
| 45, final notice | 2 | Finance Manager | 2,529.88 |

Each invoice gets the highest action its age has reached, counted in days after the due date (policy 5.1), and each draft is in `stage-3-drafts/<invoice_no>.md`.

## Why one invoice gets no reminder

- **INV-4199** (Brickyard Bistro, 1,084.06, 33 days overdue): disputed, so no reminder (6.2, 5.2). The dispute email of 2 October is in `copperleaf/emails/`, and a credit note has not been approved.

Three invoices are overdue but under 7 days, so the schedule has not reached them and the brief's reasons (`paid`, `credited`, `disputed`, `on hold`, `needs a person`) do not fit: INV-4237 (5 days), INV-4238 (5 days), INV-4245 (2 days). Nothing is drafted for them.

## Decisions and gaps

- **No approved reminder templates are in this workspace.** Policy 5.2 says reminders are drafted from them, but no file holds them. I wrote the drafts in a standard style, named by their action in the `template` column, and Rosa should approve them as templates before they are used as such.
- **The 60-day action is not a reminder.** INV-4141 (72 days) is past the 60-day row too, but that row places the account on hold, which stage 2 lists; the brief's `action_due` list stops at 45, so its reminder is the final notice.
- **No `on hold` skip.** A hold is only proposed by Ben and approved by Rosa (4.3), and nothing in the policy stops reminders while it is pending, so no invoice was skipped for it.
- **Harbourline's email of 29 October** asks for a payment plan if it cannot pay by the end of November. No written plan is agreed in the files, so its reminders continue and the hold trigger stands.

## For the check

Compare the count and total with the reminder list you checked in step 05. That file is not in this workspace, so I could not compare them myself. One difference is expected: INV-4220 was settled in stage 1 by Ben's confirmed payment, so it is not on this list.
