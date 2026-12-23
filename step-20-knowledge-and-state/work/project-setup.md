# Project setup: Copperleaf Receivables Worker

## What the project loads

- Knowledge: the five stable concepts in `work/ksor/`, each with its version:
  - `payment-terms.md`, version 1
  - `credit-limits-and-holds.md`, version 1
  - `reminder-schedule.md`, version 3 (it was 1, briefly 2, and back to the 7-day rule as 3; see below)
  - `disputes-and-credit-notes.md`, version 1
  - `write-off-approval.md`, version 1
- Not loaded: `reminder-schedule-v1.md` and `reminder-schedule-v2.md`. They are deprecated history, and only stable concepts in force are served.
- Instructions: the text in step 20, instruction 5.
- Skill: the month-end skill, if it is approved.

## One change, every copy (practice)

A pretend change from Rosa: the 7-day first reminder becomes 10 days. The KSoR recorded it the book's way, and then changed back, because the policy has not really changed.

| Version | File | Status | First reminder |
| --- | --- | --- | --- |
| 1 | `reminder-schedule-v1.md` | deprecated, points to version 2 | 7 days |
| 2 | `reminder-schedule.md` (for the test) | deprecated, points to version 3 | 10 days |
| 3 | `reminder-schedule.md` | stable | 7 days (version 1's rule) |

### Every copy that holds the reminder days

| Copy | The line that holds the days | Refreshed? |
| --- | --- | --- |
| The project's knowledge | `reminder-schedule.md`: "At 7 days overdue, the Credit Controller sends a friendly reminder email (5.1)." (version 1 held this; version 3 holds it again) | The project's copy must be refreshed to version 3, and re-tested. It was not reached from this session. |
| The step 2 summary, `step-02-markdown/work/credit-policy-summary.md`, line 34 | "- Chased at 7 (friendly reminder), 21 (second reminder with statement), 35 (phone call), 45 (final notice) and 60 (hold) days after the due date (5.1)." | No: it is a step 2 deliverable, kept as it was. |
| The skill from step 8, `work/skills/copperleaf-reminder-drafting/SKILL.md` | Not in this checkout (it lives in your Claude work). Find its reminder stages with Ctrl+F for "7". | Check it in the app. |
| The project instructions | "Answer questions about Copperleaf's rules only from the five approved concepts in this project's knowledge, and cite the concept and its version." It holds no reminder days: Ctrl+F "7" to confirm. | Nothing to change. |

Also found by searching the repo: `work/brief.md` (line 56: "action_due is the schedule's action (7 friendly reminder, 21 second reminder with statement, 35 phone call, 45 final notice)") and `work/review-contract.md` (line 16: "the one just under 7 days"). Earlier steps' folders stay as they were graded.

### The test

With version 2 loaded, ask the project: **"At how many days overdue is the first reminder sent?"** The answer must say 10 days and cite `reminder-schedule`, version 2. With version 3 loaded, the same question must say 7 days and cite version 3.

The refresh and the test are done in your app: this session works on the files only and cannot reach your Claude project.
