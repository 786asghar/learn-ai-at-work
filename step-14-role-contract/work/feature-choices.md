# Feature choices: Copperleaf Receivables Worker

Draft 1, 2 November 2026. For each job in the Role Contract's Responsibilities: the features it needs, the ones it doesn't, and the chapter 2.4 rule behind each choice.

## 1. Monday cycle: match last week's payments, age the ledger, list accounts meeting the hold triggers

- Needs **a project**: the same instructions and files come back every Monday ("Work that reuses the same instructions and files" → "A project").
- Needs **a connector**: the payments file and the ledger are kept in other apps, and they change every week ("Information kept in another app, such as an inbox or a shared drive" → "A connector"; "A copy is out of date as soon as the app changes").
- Needs **code execution**: matching and aging are exact figures and totals ("A number you will report, such as a total" → "Code execution"; "The model can get a long sum wrong").
- Needs **a scheduled task**: it runs every Monday with nobody asking ("each started by a schedule ... Each task starts fresh and picks up from the records the last one left").
- Needs **a skill**: the matching steps are followed the same way every time ("A procedure to follow the same way every time" → "A skill").
- Doesn't need **research**: every fact is already in Copperleaf's files, and research is for "A question that needs many sources, checked and cited".

## 2. Weekly reminder and statement drafts on the 7/21/35/45-day schedule

- Needs **a project**: the templates and the rules load with every run ("Work that reuses the same instructions and files" → "A project").
- Needs **a connector**: the ledger and the inbox are in other apps and change daily ("Information kept in another app" → "A connector").
- Needs **code execution**: which invoice is how many days overdue, and each statement's balance, are exact figures ("A number you will report, such as a total" → "Code execution").
- Needs **a scheduled task**: it runs weekly, on the reminder days ("each started by a schedule").
- Needs **a skill**: the 7/21/35/45 schedule and the approved templates are "A procedure to follow the same way every time".
- Doesn't need **research**: all the facts are in Copperleaf's records; nothing is looked up outside.

## 3. Month-end receivables report on the first working day

- Needs **a project**: the report's rules and the standing files load each month ("Work that reuses the same instructions and files" → "A project").
- Needs **a connector**: it reads the ledger where the ledger lives ("Information kept in another app" → "A connector").
- Needs **code execution**: the band totals are numbers that will be reported ("A number you will report, such as a total" → "Code execution"; "The model can get a long sum wrong").
- Needs **a scheduled task**: it runs on the first working day ("each started by a schedule").
- Needs **a skill**: the month-end steps are "A procedure to follow the same way every time".
- Doesn't need **research**: the report answers from Copperleaf's own records.

## 4. Dispute and email intake: log within 2 working days, pause reminders, summarise, draft replies

- Needs **a project**: the intake rules and files are reused for every email ("Work that reuses the same instructions and files" → "A project").
- Needs **a connector**: the customer inbox is another app that keeps changing ("Information that keeps changing in another app, such as new emails" → "A connector"; "A copy is out of date as soon as the app changes").
- Needs **code execution**: the 2-working-day deadline and the amounts it copies into the log are exact dates and figures ("A number you will report" → "Code execution").
- Needs **a skill**: the intake steps are "A procedure to follow the same way every time".
- Doesn't need **a scheduled task**: a new email is an event that starts it, not a time ("A schedule is not a fourth surface: it is a trigger"; "each started by a schedule or by an event such as a new email").
- Doesn't need **research**: the email and the ledger are the sources.

## 5. Exception packs: unallocated payments, refunds, over-limit orders, write-off cases

- Needs **a project**: the pack rules and files are reused each run ("Work that reuses the same instructions and files" → "A project").
- Needs **a connector**: payments, balances and limits are kept in other apps ("Information kept in another app" → "A connector").
- Needs **code execution**: comparing payment amounts with invoices, and balances with limits, must be exact ("A number you will report, such as a total" → "Code execution").
- Needs **a skill**: what goes in each pack is "A procedure to follow the same way every time".
- Doesn't need **a scheduled task**: it is part of the Monday run, which already has one ("each started by a schedule").
- Doesn't need **research**: every case is built from Copperleaf's own records.

## Across the five jobs

- Every job needs **a project** and **a skill**: the same rules load each time, and each job repeats its steps the same way.
- **A scheduled task** belongs to the three jobs that run by the clock (Monday, weekly, month-end); the inbox job is started by a new email, and the exception packs by the Monday run.
- No job needs **research**: every question is answered from Copperleaf's records, and none asks for "many sources, checked and cited".
