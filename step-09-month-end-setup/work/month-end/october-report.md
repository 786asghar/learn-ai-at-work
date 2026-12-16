# Copperleaf Supply: month-end receivables report (October)

> Run date: Monday 2 November 2026. Inputs: `invoices.csv`, `payments-week-44.csv`, `customers.csv`, `corrections.csv`. Policy: Copperleaf credit and collections policy, version 4.0. Made by the `copperleaf-month-end` skill.

## Totals

| | Amount |
| --- | ---: |
| **Total open** | **36,878.25** |
| Not yet due | 18,028.55 |
| 1 to 30 days | 12,441.91 |
| 31 to 60 days | 3,908.97 |
| 61 to 90 days | 1,414.76 |
| Over 90 days | 0.00 |
| Disputed (kept out of the bands) | 1,084.06 |

The five bands add up to 35,794.19; with the disputed total, 36,878.25, which is the total open.

## Unallocated payments

| Payment | Payer | Amount | Why it is unallocated |
| --- | --- | ---: | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 is already paid |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | reference is not one invoice number |
| PAY-9036 | Station Square Kiosks | 120.00 | amount does not equal the open amount; 281.05 confirmed in corrections.csv |
| PAY-9037 | Riverside Deli | 495.46 | reference is not one invoice number |
| PAY-9042 | Little Fern Café | 212.40 | reference is not one invoice number |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 was already paid by another payment |
| | **Total** | **2,413.22** | |

## Five largest balances against credit limits

| Customer | Balance | Credit limit | Share of limit |
| --- | ---: | ---: | ---: |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 40.8% |
| The Lantern Room | 6,484.91 | 7,000.00 | 92.6% |
| Westgate College Catering | 4,699.53 | 15,000.00 | 31.3% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 34.5% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 21.6% |

## Accounts meeting the hold rule (policy 4.1)

| Customer | Balance | Credit limit | Why |
| --- | ---: | ---: | --- |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | INV-4141 is 72 days overdue |

These are proposed holds: the Credit Controller proposes and Rosa approves (policy 4.3).

## Invoices at the 45-day final-notice stage

| Invoice | Customer | Days overdue | Open amount |
| --- | --- | ---: | ---: |
| INV-4141 | Harbourline Hotels Group | 72 | 1,414.76 |
| INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 |

Draft notices only: Rosa signs and sends the final notice (policy 5.1).

## Corrections read this run

| Payment | Invoice | Amount | Confirmed by | Date | Note |
| --- | --- | ---: | --- | --- | --- |
| PAY-9035 | INV-4247 | 50.49 | Rosa | 2026-11-02 | Part payment approved by Rosa; 50.50 stays open on INV-4247 |
| PAY-9036 | INV-4242 | 281.05 | Rosa | 2026-11-02 | Approved by Rosa; the extra 120.00 stays unallocated (policy 8.1) |
| PAY-9038 | INV-4197 | 1,395.69 | Rosa | 2026-11-02 | Approved by Rosa; matches Westgate's remittance (email 04) |
| PAY-9038 | INV-4256 | 1,442.92 | Rosa | 2026-11-02 | Approved by Rosa; matches Westgate's remittance (email 04) |

## Needs a person

- Contact the payers of the unallocated payments within 5 working days (policy 8.2): PAY-9040, PAY-9041, PAY-9036, PAY-9037, PAY-9042, PAY-9039.
- INV-4199 (Brickyard Bistro, 1,084.06) is disputed; no reminder until it is settled (policy 6.2).
- Rosa to approve or refuse the proposed holds above (policy 4.3).
- Rosa to sign and send the final notices above, after reading each one.
- 4 correction rows were applied, each confirmed by a named person.

---

Draft. Nothing has been sent.
