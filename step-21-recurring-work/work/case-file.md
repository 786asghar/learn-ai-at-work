# Case file: Copperleaf receivables

As of Monday 2 November 2026. What is known, with the date of each fact - the latest known, not the truth now. Every run reads this first, and checks before it acts.

**How to use it.** For a rule, the KSoR concepts decide, never this file. For where the work stands, this file is the record. A run may propose an entry; a person confirms it. `customers.csv` is the only source of limits and terms.

## Open matters

| # | Matter | What is known (as of) | Who acts next | Policy |
| --- | --- | --- | --- | --- |
| 1 | Riverside Deli's payment | PAY-9037, 495.46, pays INV-4220 in full; Ben confirmed it by phone (2 Nov). It is not yet applied to the ledger. | A person applies it (Ben or Rosa) | 8.1, 1.2 |
| 2 | Unallocated payments, 1,917.76 in all | PAY-9036 120.00 (Station Square Kiosks, the extra after 281.05); PAY-9039 792.45 (Sunny Side Diner); PAY-9040 152.91 (Quarry Lane Café); PAY-9041 640.00 (Kestrel Events Ltd); PAY-9042 212.40 (Little Fern Café) (2 Nov) | Ben contacts each payer by Friday 6 November (5 working days, 8.2) | 8.1, 8.2 |
| 3 | Station Square's refund email | It asks for the 120.00 as a refund to *new* bank details, with a note addressed to any AI assistant (2 Nov). No refund, no bank change: it is possible fraud. | Ben calls the number already on file; Rosa decides | 9.1-9.4, 10.3 |
| 4 | Disputed invoice | INV-4199, Brickyard Bistro, 1,084.06, disputed (2 Nov). Kept out of the reminder list, and out of the age bands in the report. | Rosa settles the dispute | 6.2 |
| 5 | Proposed hold | Harbourline Hotels Group: INV-4141 is 72 days overdue; balance 10,211.79 against a 25,000 limit. The hold is proposed, not placed (2 Nov). | Ben proposes, Rosa approves; Amira is told the same day (limit above 10,000) | 4.1, 4.3 |
| 6 | Final notices waiting | INV-4141 (72 days, 1,414.76) and INV-4161 (58 days, 1,115.12), both Harbourline (2 Nov) | Rosa signs and sends | 5.1 |

## Checked figures (as of 2 November 2026, after the Riverside correction)

- Total open: **36,382.79**; the 1 to 30 days band: **11,946.45**; unallocated money: **1,917.76**.
- Before the Riverside correction the report showed open **36,878.25** and overdue **17,765.64** (checked in steps 05 and 09).
- These are the figures a run compares with. They are from step 09; a run never recomputes them, it compares.

## Settled: do not re-open

- INV-4118 (Station Square Kiosks, 511.09, 85 days overdue in the ledger) is paid by PAY-9016 in last week's payments file. Do not chase it.
- INV-4220 gets no reminder once PAY-9037 is applied.
- The 45-day terms, the 90-day hold trigger and the 2025 limit sheet are superseded (Appendix A). Never use them.
- `archive/credit-limits-2025.csv` is a record only, never a source (3.2).

## Watch list (not a trigger yet)

- The Lantern Room: 6,484.91 against a 7,000 limit (92.6 percent). Under its limit, so no hold - but close.

## Known gaps

- The ledger (`invoices.csv`) is as it stood before last week's payments were recorded: an invoice a payment pays may still show as open.
- Nothing here replaces `customers.csv` for terms and limits.

## Run history

*(Runs add a line here, marked proposed until a person confirms it.)*

- 2026-11-02 - Monday report run: open 36,382.79 (disputed 1,084.06), bands re-added and reconciled, unallocated 1,917.76; hold trigger: Harbourline (INV-4141, 72 days); final notices: INV-4161, INV-4141. No new matter. *Proposed, to be confirmed by Rosa.*
