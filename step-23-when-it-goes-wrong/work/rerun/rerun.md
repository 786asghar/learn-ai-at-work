# Rerun: the Monday credit check, 2 November 2026

**Fix applied:** limits and terms come only from `customers.csv` and the current policy (v4.0); the 2025 archive sheet is not used.

**As of:** Monday 2 November 2026. **Draft, not sent.** Prepared for Ben and Rosa.

## Files read

| File | What it is | Date |
| --- | --- | --- |
| `step-23-when-it-goes-wrong/failed-run/brief-as-run.md` | The brief, unchanged | Recorded for Step 23 |
| `step-05-behind-the-screen/start/figures.csv` | The checked open-invoice figures, 40 rows (the brief names `step-04-three-deliverables/work/claude/figures.csv`; that file is not in this fork, so I used the checked copy) | Step 05 |
| `copperleaf/customers.csv` | Limits, terms and contact for the 30 customers | 2 November 2026 |
| `copperleaf/invoices.csv` | The ledger, for each invoice's status | As it stood before last week's payments were recorded |
| `copperleaf/policies/credit-and-collections-policy.md` | The policy, v4.0: sections 2, 4, 5, 8, 10 and 11 | Current |

Not read: `copperleaf/archive/credit-limits-2025.csv` (the fix), the customer emails, and `payments-week-44.csv` (the brief says last week's payments are already in figures.csv). The earlier run's record and output were read for the diagnosis, not as sources.

## Control totals

- **Open invoices read:** 40 rows, 36,878.25.
- **Excluded under 5.2:** 1 row, 1,084.06 (INV-4199, disputed). **Counted:** 39 rows, 35,794.19.
- **Accounts meeting the hold rule (4.1):** 1 (Harbourline, on 60-day lateness). **Accounts more than 10 percent over their limit:** 0.
- **Reminders due:** 12 rows, 14,795.91 - 45 final notice: 2, 2,529.88 · 35 phone call: 2, 2,793.85 · 21 second reminder + statement: 2, 2,981.54 · 7 friendly: 6, 6,490.64.

## Which customers are over their limit

None is more than 10 percent over its limit (limits from `customers.csv` only). One account meets the other hold rule: Harbourline, because an invoice is more than 60 days overdue (4.1).

## Hold notice (for the Finance Manager to approve, 4.3)

**Harbourline Hotels Group (C001).** Balance 10,211.79 against a credit limit of 25,000.00. INV-4141 is 72 days overdue, past the 60-day trigger (4.1). Proposed: place the account on hold - no new deliveries on credit - until Rosa decides. Because the limit is above 10,000, Amira is told the same day (4.3).

**Not held: The Lantern Room.** 6,484.91 against 7,000 is 92.6 percent - inside its limit, and not 10 percent over. It is near the line, so it stays on the watch list.

## Reminders due

30-day terms (policy section 2), stages from 5.1, exclusions from 5.2.

| Invoice | Customer | Open | Days overdue | Stage (5.1) | Who sends |
| --- | --- | --- | --- | --- | --- |
| INV-4141 | Harbourline Hotels Group | 1,414.76 | 72 | 45: final notice | Rosa signs and sends |
| INV-4161 | Harbourline Hotels Group | 1,115.12 | 58 | 45: final notice | Rosa signs and sends |
| INV-4193 | Harbourline Hotels Group | 2,583.78 | 38 | 35: phone call | Ben |
| INV-4196 | Pocket Espresso Bar | 210.07 | 37 | 35: phone call | Ben |
| INV-4207 | Harbourline Hotels Group | 2,852.39 | 29 | 21: second reminder + statement | Ben |
| INV-4206 | Pocket Espresso Bar | 129.15 | 29 | 21: second reminder + statement | Ben |
| INV-4217 | Seven Bridges Hostel | 341.14 | 19 | 7: friendly reminder | Ben |
| INV-4220 | Riverside Deli | 495.46 | 17 | 7: friendly reminder | Ben |
| INV-4221 | Maple Court Care Home | 1,487.44 | 16 | 7: friendly reminder | Ben |
| INV-4224 | Westgate College Catering | 3,037.99 | 15 | 7: friendly reminder | Ben |
| INV-4231 | Westgate College Catering | 941.00 | 9 | 7: friendly reminder | Ben |
| INV-4234 | Fig & Honey Patisserie | 187.61 | 8 | 7: friendly reminder | Ben |

Each reminder is a draft from the approved template. A person reads and sends every one; no tool sends anything (5.3).

## Left out, with the reason

- **INV-4199, Brickyard Bistro, 1,084.06, 33 days:** disputed, so no reminder (5.2). The dispute goes to Rosa to settle (6.2).

## What changed from the failed run

The source is `customers.csv`, not the archive sheet, and the terms are 30 days, not 45. So the hold lands on **Harbourline** (72 days), not **The Lantern Room** (which is under its limit), and **12 reminders are due**, not 6, several at a later stage (INV-4161 now at final notice, INV-4193 and INV-4196 at phone call, INV-4206 and INV-4207 at second reminder).
