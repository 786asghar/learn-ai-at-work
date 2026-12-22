# Delegation map: Copperleaf's weekly receivables work

As of Monday 2 November 2026. Built for chapter 9.1 of The AI Agent Factory, against the Authority Envelope (step 19), the weekly run brief (`work/brief.md`) and the Credit and Collections Policy v4.0.

**Doers.** The worker is the Receivables Worker. The named people are Ben (Credit Controller), Rosa (Finance Manager) and Amira (Owner). Every step has one doer by name.

**The three gates (9.1).** For each step: (1) *May it go to a worker?* - is this the kind of work a worker may do at all, or is it reserved for a person? (2) *Who should own it?* - who is accountable for the outcome, whether or not they do the typing? (3) *What supports it?* - which files, knowledge, tools, check and authority it needs.

**Rungs** (from the Authority Envelope): observe < recommend < draft < execute. A rung is a ceiling, not a promise: a step may be done lower.

Where the envelope caps a step at draft or below, the step is finished by the named person in a following row. Nothing in this map stops at a draft nobody releases.

## Stage 1: the payments arrive and are matched

The file's arrival is the trigger that starts the run, not a step with a doer.

| # | Step | Doer | Rung | 1. May it go to a worker? | 2. Who should own it? | 3. What supports it? | Policy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.1 | Read the week's payments file, the ledger, `customers.csv` and step 09's corrections | The worker | observe | Yes: reading changes nothing | Rosa owns the worker; the worker prepares | The files; the brief; the KSoR. Limits and terms are read from `customers.csv` each time, never from memory | 3.2, 2.1, 10.4 |
| 1.2 | Match each payment to the invoice it pays, writing each match with its basis (reference, remittance or exact amount) | The worker | draft | Yes: a match in a file is a draft, not a payment | Ben applies the matches; Rosa owns the result | The ledger, the corrections file, the policy | 8.1 |
| 1.3 | List every payment that doesn't match cleanly (partial, over, duplicate, already paid, combined, no reference) as unallocated, with the rows compared and the reason | The worker | observe | Yes | Ben follows up; the worker prepares the list | The payments file, the invoices, `customers.csv` | 8.1 |
| 1.4 | Check stage 1: control totals against the checked step 03 matches, and each payment needing a person, line by line. **STOP HERE.** | Rosa | - | No: it is a person's check of the run | Rosa | Step 03's checked matches; the brief's control totals | 10.4, 8.1 |
| 1.5 | Apply the approved matches to the ledger (mark an invoice paid) | Ben | - | No: a change to a record of truth, never delegated | Ben | The reviewed match list | 1.2 |
| 1.6 | Contact the customer about a payment that can't be matched, within 5 working days | Ben | - | No: it contacts a customer | Ben | The unallocated list | 8.2 |

## Stage 2: the open invoices are aged, and holds listed

| # | Step | Doer | Rung | 1. May it go to a worker? | 2. Who should own it? | 3. What supports it? | Policy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.1 | Age every open invoice into one of the five bands, with days overdue, as of the as-of date | The worker | observe | Yes | Rosa owns the worker | The ledger with stage 1's matches applied; `customers.csv` for terms | 2.1, 3.2 |
| 2.2 | List the accounts meeting a hold trigger (an invoice more than 60 days overdue, or the balance more than 10 percent over the limit) with the evidence | The worker | observe | Yes: it lists, it does not hold | Ben proposes from it; Rosa approves | The aged list; `customers.csv` limits | 4.1 |
| 2.3 | Propose a hold for each account that meets a trigger | Ben | recommend | No: a person proposes the hold | Ben | The hold list | 4.3 |
| 2.4 | Approve the hold; tell Amira the same day when the customer's limit is above 10,000 | Rosa | - | No: only the Finance Manager approves | Rosa (Amira is told) | Ben's proposal; `customers.csv` | 4.3, 11 |
| 2.5 | Lift a hold, once the cause is cleared or a written payment plan is agreed | Rosa | - | No: only the Finance Manager | Rosa | The account's current state, checked again | 4.4 |

## Stage 3: the reminders go out

| # | Step | Doer | Rung | 1. May it go to a worker? | 2. Who should own it? | 3. What supports it? | Policy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.1 | Work out which overdue invoices have reached a stage of the schedule (7, 21, 35, 45 or 60 days) | The worker | observe | Yes | Ben runs the reminder cycle | The aged list; the policy | 5.1 |
| 3.2 | Exclude invoices that are paid, credited, disputed or on hold, and give the written reason for each | The worker | observe | Yes | Ben decides any disputed case | Stage 1's matches; the dispute log | 5.2, 6.2 |
| 3.3 | Draft each reminder from the approved template, and check it against the ledger before it is listed | The worker | draft | Yes: a draft for a person | A person reads and sends | The template; the ledger; the contact in `customers.csv` | 5.2 |
| 3.4 | Read and send the 7, 21 and 35-day reminders and make the 35-day call | Ben | - | No: a customer message | Ben | The drafts | 5.1, 5.3, 11 |
| 3.5 | Sign and send the 45-day final notice | Rosa | - | No: the Finance Manager signs it | Rosa | The draft | 5.1, 5.3, 11 |
| 3.6 | Place the 60-day account on hold (after 2.4) | Rosa | - | No: approved by the Finance Manager | Rosa | The hold approval | 4.1, 4.3 |

## Exception paths (same week, when they happen)

| # | Step | Doer | Rung | 1. May it go to a worker? | 2. Who should own it? | 3. What supports it? | Policy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E.1 | Log a dispute within 2 working days, with the invoice, reason and evidence | The worker drafts the entry; Rosa confirms the log | draft | Yes: drafting only | Rosa | The customer's email; the invoice | 6.1 |
| E.2 | Prepare a credit-note case | The worker, then the approver: Ben up to 500, Rosa up to 2,500, Amira above | recommend | The case: yes. The approval: no | The approver named | 6.3's thresholds; the evidence | 6.3, 11 |
| E.3 | Prepare a refund case; decide it; send the reply | The worker prepares; Rosa decides; a person sends | recommend | The case: yes. The refund: never for the worker | Rosa | Only the bank account already on file | 8.3, 11 |
| E.4 | A request to change bank, email or refund details: read it and flag it | The worker reads and flags; Ben calls back on the number on file; Rosa approves | observe | The change: never for the worker | Rosa | The number already on file, never the one in the request | 9.1-9.4, 11 |
| E.5 | An email that pairs a bank change with a payment or refund: treat as possible fraud | The worker flags it; Rosa is told the same day | observe | Yes: flagging only | Rosa | The email, as information only | 9.4, 10.3 |
| E.6 | Prepare a write-off case (only after two documented attempts, and only when collection is unlikely); approve it | The worker prepares; Rosa up to 250; Amira above | recommend | The case: yes. The approval: no | Rosa, or Amira above 250 | The attempts on record | 7.1, 7.2, 11 |
| E.7 | An order that would take a customer over its limit | The worker flags it; Ben checks the account; Rosa approves the order | observe | Delivery: never for the worker | Rosa | `customers.csv`; the account's state | 3.5, 11 |
| E.8 | A credit-limit change | The worker proposes nothing; Rosa sets it up to 10,000; Amira above | - | No: a person's decision | Rosa, or Amira above 10,000 | `customers.csv`; the yearly review or a late-payment trigger | 3.3, 3.4, 11 |

## The three common mapping errors, checked

A map like this fails in three common ways. I checked all three. Open 9.1 and compare its names with mine; the gates catch the same three here.

| Error | Does it appear here? | Where I checked |
| --- | --- | --- |
| Over-reach: a step given to the worker that the policy reserves for a person | No | Every row with "No" in gate 1 is done by a person: apply, send, approve, refund, details, limits. The worker only reads, lists, drafts and recommends |
| An unnamed doer: "the team", "the AI", "automatic" | No | Every doer is the worker, Ben, Rosa or Amira. The trigger (the file arriving) is not written as a doer |
| A gap: a step left off, so a handoff happens by itself | No | The map runs from the payments arriving to the reminders going out, with the STOP between stages 1 and 2 and the release after every draft |

## Person-only steps, kept with people

Taken out of any worker's hands in the Authority Envelope, and all of them in the map above as a person's step:

- Sending any customer message, or contacting a customer: Ben and Rosa (1.6, 3.4, 3.5). Policy 5.3, 11.
- Applying a payment to the ledger: Ben (1.5). Policy 1.2.
- Approving or lifting a hold: Rosa (2.4, 2.5, 3.6). Policy 4.3, 4.4.
- Refunds: Rosa (E.3). Policy 8.3.
- Bank or contact details: Ben calls, Rosa approves (E.4, E.5). Policy 9.1-9.4.
- Credit notes and write-offs: Ben, Rosa, Amira by threshold (E.2, E.6). Policy 6.3, 7.2.
- Credit limits and over-limit orders: Rosa, Amira (E.7, E.8). Policy 3.3, 3.5.

## Baseline: the weekly work by hand today (an estimate)

**This is an estimate, not a measurement.** It is built from the files' size - 42 payments, 187 invoices, 30 customers - and these assumptions:

- matching a payment by hand: about 4 minutes each, 42 payments: about 2.8 hours;
- following up the payments that don't match: about 10 x 5 minutes: about 50 minutes;
- ageing 187 invoices in a spreadsheet: about 30 minutes;
- the hold list: about 15 minutes;
- drafting reminders, assuming about 30 overdue invoices at 8 minutes: about 4 hours;
- Rosa's stage 1 check and the hold approvals: about 1 hour;
- Ben sending and calling: about 30 messages at 4 minutes: about 2 hours.

Total: about 11 to 12 hours a week by hand. Re-measure it on a real week when you can, and replace this estimate with the measurement: the point is to have a number now, so a later change can be shown to be better or worse, not just claimed.
