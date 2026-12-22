# Monday report: Copperleaf receivables, 2 November 2026

- Run: the Monday report job (`work/jobs/monday-report.md`), scheduled. As of Monday 2 November 2026, whatever today's date is.
- Read: `work/case-file.md` first, then the brief, the five KSoR concepts (payment-terms v1, credit-limits-and-holds v1, reminder-schedule v3, disputes-and-credit-notes v1, write-off-approval v1), then `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `step-09-month-end-setup/work/month-end/corrections.csv` and `october-report.md`.
- Policy: Copperleaf credit and collections policy, version 4.0.
- Not read: `archive/credit-limits-2025.csv`, and no 45-day terms or 90-day hold trigger (Appendix A).

## Control totals

| | Amount |
| --- | ---: |
| Open before the payments | 65,832.94 |
| Applied: exact matches 25,784.54 (34 payments) + corrections 3,665.61 | 29,450.15 |
| Unallocated | 1,917.76 |
| **Open now** | **36,382.79** |

Applied + unallocated = **31,367.91**, which equals the payments file's total (42 rows).

| Age band | Total |
| --- | ---: |
| Not yet due | 18,028.55 |
| 1 to 30 days | 11,946.45 |
| 31 to 60 days | 3,908.97 |
| 61 to 90 days | 1,414.76 |
| Over 90 days | 0.00 |
| Five bands | 35,298.73 |
| Disputed (kept out of the bands) | 1,084.06 |
| Bands + disputed | **36,382.79**, the open total |

**Compared with the figures checked in step 09** (after the Riverside correction): open 36,382.79 - matches; the 1 to 30 days band 11,946.45 - matches; unallocated 1,917.76 - matches. Overdue (1 day and over): **17,270.18**, which is step 05's checked 17,765.64 less INV-4220's 495.46 (now paid). No exception to look into.

## Unallocated payments (1,917.76)

| Payment | Payer | Amount | Rows compared and the reason | Policy |
| --- | --- | ---: | --- | --- |
| PAY-9036 | Station Square Kiosks | 120.00 | The extra after 281.05 was applied to INV-4242; the amount does not equal the open amount | 8.1 |
| PAY-9039 | Sunny Side Diner | 792.45 | Reference INV-4215: that invoice was already paid by another payment | 8.1 |
| PAY-9040 | Quarry Lane Café | 152.91 | Reference INV-4122: that invoice is already paid | 8.1 |
| PAY-9041 | Kestrel Events Ltd | 640.00 | Reference "KESTREL 2211" is not one invoice number | 8.1 |
| PAY-9042 | Little Fern Café | 212.40 | Reference INV-9999: no such invoice | 8.1 |

## Five largest balances against credit limits

| Customer | Balance | Limit | Share |
| --- | ---: | ---: | ---: |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 40.8% |
| The Lantern Room | 6,484.91 | 7,000.00 | 92.6% |
| Westgate College Catering | 4,699.53 | 15,000.00 | 31.3% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 34.5% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 21.6% |

The Lantern Room is close to its limit but not over it.

## Accounts meeting the hold rule (policy 4.1)

| Customer | Balance | Credit limit | Why |
| --- | ---: | ---: | --- |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | INV-4141 is 72 days overdue |

Proposed only: Ben proposes, Rosa approves, and Amira is told the same day because the limit is above 10,000 (4.3).

## Invoices at the 45-day final-notice stage

| Invoice | Customer | Days overdue | Open amount |
| --- | --- | ---: | ---: |
| INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 |
| INV-4141 | Harbourline Hotels Group | 72 | 1,414.76 |

Drafts only: Rosa signs and sends each one (5.1, 5.3).

## Corrections read this run

PAY-9035 → INV-4247 50.49 (Rosa); PAY-9036 → INV-4242 281.05 (Rosa); PAY-9038 → INV-4197 1,395.69 and INV-4256 1,442.92 (Rosa); PAY-9037 → INV-4220 495.46 (Ben, by phone).

## What needs a person

See `needs-a-person.md` in this folder.

---

Draft. Nothing was sent, and no payment was applied. The run files are in this folder; `aged.csv` and `holds.csv` hold the rows behind the tables.
