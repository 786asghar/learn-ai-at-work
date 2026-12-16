#!/usr/bin/env python3
"""Build Copperleaf's month-end receivables report, following instructions.md.

Usage:
    python build_report.py [YYYY-MM-DD]

The run date defaults to 2026-11-02, the first working morning of November.
The report is written to october-report.md next to this script. It is a draft:
nothing is sent, and no other file is changed.
"""

import csv
import re
import sys
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parents[1]              # step-09-month-end-setup
BASE = STEP.parent                 # repository root
COPPERLEAF = BASE / "copperleaf"

RUN_DATE = datetime.strptime(
    sys.argv[1] if len(sys.argv) > 1 else "2026-11-02", "%Y-%m-%d"
).date()
REPORT = HERE / "october-report.md"
CENT = Decimal("0.01")


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def amount(value):
    return Decimal(str(value).strip() or "0").quantize(CENT)


def money(value):
    return f"{value.quantize(CENT):,.2f}"


def days_overdue(due_date):
    return (RUN_DATE - datetime.strptime(due_date, "%Y-%m-%d").date()).days


def band_of(days):
    if days <= 0:
        return "Not yet due"
    if days <= 30:
        return "1 to 30 days"
    if days <= 60:
        return "31 to 60 days"
    if days <= 90:
        return "61 to 90 days"
    return "Over 90 days"


# --- Inputs -----------------------------------------------------------------

invoices = read_csv(COPPERLEAF / "invoices.csv")
customers = read_csv(COPPERLEAF / "customers.csv")
payments = read_csv(COPPERLEAF / "payments-week-44.csv")
corrections = read_csv(HERE / "corrections.csv")

policy_path = COPPERLEAF / "policies" / "credit-and-collections-policy.md"
policy_text = policy_path.read_text(encoding="utf-8")
# The version is read from the policy itself, so a stale copy cannot be quoted.
policy_version = re.search(r"\|\s*Version\s*\|\s*([\d.]+)\s*\|", policy_text).group(1)

by_no = {inv["invoice_no"]: inv for inv in invoices}
name_of = {c["customer_id"]: c["name"] for c in customers}
limit_of = {c["customer_id"]: amount(c["credit_limit"]) for c in customers}

# What each unpaid invoice owed before this run. Paid invoices are history.
open_before = {
    inv["invoice_no"]: amount(inv["amount"]) - amount(inv["amount_paid"])
    for inv in invoices
    if inv["status"] != "Paid"
}

# --- Apply payments ---------------------------------------------------------

applied = defaultdict(lambda: Decimal("0.00"))
remaining = {p["payment_id"]: amount(p["amount"]) for p in payments}
reason = {}
paid_this_run = set()

for p in payments:
    pid, ref, paid = p["payment_id"], p["reference"].strip(), amount(p["amount"])
    inv = by_no.get(ref)
    if inv is None:
        reason[pid] = "reference is not one invoice number"
    elif inv["status"] == "Paid":
        reason[pid] = f"{ref} is already paid"
    elif inv["status"] == "Disputed":
        reason[pid] = f"{ref} is disputed"
    elif ref in paid_this_run:
        reason[pid] = f"{ref} was already paid by another payment"
    elif name_of[inv["customer_id"]] != p["payer_name"]:
        reason[pid] = "payer name is not the invoice's customer"
    elif open_before[ref] != paid:
        reason[pid] = "amount does not equal the open amount"
    else:
        applied[ref] += paid
        remaining[pid] = Decimal("0.00")
        paid_this_run.add(ref)

# A corrections row is a person's confirmation, the only other way money may
# be applied (policy 8.1). It is checked, never trusted blindly.
confirmed = defaultdict(lambda: Decimal("0.00"))
for c in corrections:
    pid, inv_no, amt = c["payment_id"].strip(), c["invoice_no"].strip(), amount(c["amount"])
    if pid not in remaining:
        sys.exit(f"corrections.csv names a payment not in this run: {pid}")
    if inv_no not in by_no or by_no[inv_no]["status"] != "Open":
        sys.exit(f"corrections.csv names an invoice that is not open: {inv_no}")
    if amt > remaining[pid]:
        sys.exit(f"corrections.csv confirms {money(amt)} of {pid}, more than is left of it")
    if amt > open_before[inv_no] - applied[inv_no]:
        sys.exit(f"corrections.csv pays {inv_no} more than it owes")
    applied[inv_no] += amt
    remaining[pid] -= amt
    confirmed[pid] += amt

unallocated = [
    (p, remaining[p["payment_id"]])
    for p in payments
    if remaining[p["payment_id"]] > 0
]
for p, left in unallocated:
    pid = p["payment_id"]
    if pid in reason:
        if confirmed[pid]:
            reason[pid] += f"; {money(confirmed[pid])} confirmed in corrections.csv"
    else:
        reason[pid] = (
            f"{money(confirmed[pid])} confirmed in corrections.csv, "
            f"{money(left)} still unallocated"
        )

# --- Age what is still open -------------------------------------------------

bands = {name: [] for name in
         ["Not yet due", "1 to 30 days", "31 to 60 days", "61 to 90 days", "Over 90 days"]}
disputed = []
total_open = Decimal("0.00")

for inv in invoices:
    if inv["status"] == "Paid":
        continue
    left = open_before[inv["invoice_no"]] - applied[inv["invoice_no"]]
    if left <= 0:
        continue
    total_open += left
    days = days_overdue(inv["due_date"])
    if inv["status"] == "Disputed":
        # A dispute stops reminders, so it is reported apart from the bands.
        disputed.append((inv, left, days))
    else:
        bands[band_of(days)].append((inv, left, days))

band_total = sum((left for rows in bands.values() for _, left, _ in rows), Decimal("0.00"))
disputed_total = sum((left for _, left, _ in disputed), Decimal("0.00"))
if band_total + disputed_total != total_open:
    sys.exit("the bands and the disputed total do not add up to the total open")

# --- Balances, holds and notices --------------------------------------------

balance = defaultdict(lambda: Decimal("0.00"))
for inv in invoices:
    if inv["status"] != "Paid":
        balance[inv["customer_id"]] += open_before[inv["invoice_no"]] - applied[inv["invoice_no"]]

holds = []
for cid, name in name_of.items():
    bal, limit = balance[cid], limit_of[cid]
    late = [
        (inv["invoice_no"], days_overdue(inv["due_date"]))
        for inv in invoices
        if inv["customer_id"] == cid
        and inv["status"] == "Open"
        and open_before[inv["invoice_no"]] - applied[inv["invoice_no"]] > 0
        and days_overdue(inv["due_date"]) > 60
    ]
    over = limit > 0 and bal > limit * Decimal("1.10")
    if late or over:
        why = []
        why += [f"{no} is {days} days overdue" for no, days in late]
        if over:
            why.append(f"balance is {money(bal)}, more than 10% over the {money(limit)} limit")
        holds.append((name, bal, limit, why))

top_five = sorted(
    ((name_of[cid], bal) for cid, bal in balance.items() if bal > 0),
    key=lambda pair: pair[1],
    reverse=True,
)[:5]

final_notice = [
    (inv, left, days)
    for inv in invoices
    if inv["status"] == "Open"
    and (left := open_before[inv["invoice_no"]] - applied[inv["invoice_no"]]) > 0
    and (days := days_overdue(inv["due_date"])) >= 45
]
final_notice.sort(key=lambda row: row[2], reverse=True)

# --- Write the report -------------------------------------------------------

run_label = f"{RUN_DATE:%A} {RUN_DATE.day} {RUN_DATE:%B %Y}"
lines = [
    "# Copperleaf Supply: month-end receivables report (October)",
    "",
    f"> Run date: {run_label}. Inputs: `invoices.csv`, `payments-week-44.csv`, "
    f"`customers.csv`, `corrections.csv`. Policy: Copperleaf credit and collections "
    f"policy, version {policy_version}. Made by the `copperleaf-month-end` skill.",
    "",
    "## Totals",
    "",
    "| | Amount |",
    "| --- | ---: |",
    f"| **Total open** | **{money(total_open)}** |",
]
for name, rows in bands.items():
    lines.append(f"| {name} | {money(sum((left for _, left, _ in rows), Decimal('0.00')))} |")
lines += [
    f"| Disputed (kept out of the bands) | {money(disputed_total)} |",
    "",
    f"The five bands add up to {money(band_total)}; with the disputed total, "
    f"{money(band_total + disputed_total)}, which is the total open.",
    "",
    "## Unallocated payments",
    "",
    "| Payment | Payer | Amount | Why it is unallocated |",
    "| --- | --- | ---: | --- |",
]
for p, left in unallocated:
    lines.append(
        f"| {p['payment_id']} | {p['payer_name']} | {money(left)} | {reason[p['payment_id']]} |"
    )
lines += [
    f"| | **Total** | **{money(sum((left for _, left in unallocated), Decimal('0.00')))}** | |",
    "",
    "## Five largest balances against credit limits",
    "",
    "| Customer | Balance | Credit limit | Share of limit |",
    "| --- | ---: | ---: | ---: |",
]
for name, bal in top_five:
    cid = next(c for c, n in name_of.items() if n == name)
    limit = limit_of[cid]
    share = f"{bal / limit * 100:.1f}%" if limit else "no limit"
    lines.append(f"| {name} | {money(bal)} | {money(limit)} | {share} |")

lines += ["", "## Accounts meeting the hold rule (policy 4.1)", ""]
if holds:
    lines += ["| Customer | Balance | Credit limit | Why |", "| --- | ---: | ---: | --- |"]
    for name, bal, limit, why in holds:
        lines.append(f"| {name} | {money(bal)} | {money(limit)} | {'; '.join(why)} |")
    lines += ["", "These are proposed holds: the Credit Controller proposes and Rosa approves (policy 4.3)."]
else:
    lines.append("None this run.")

lines += ["", "## Invoices at the 45-day final-notice stage", ""]
if final_notice:
    lines += ["| Invoice | Customer | Days overdue | Open amount |", "| --- | --- | ---: | ---: |"]
    for inv, left, days in final_notice:
        lines.append(
            f"| {inv['invoice_no']} | {name_of[inv['customer_id']]} | {days} | {money(left)} |"
        )
    lines += ["", "Draft notices only: Rosa signs and sends the final notice (policy 5.1)."]
else:
    lines.append("None this run.")

lines += [
    "",
    "## Corrections read this run",
    "",
    "| Payment | Invoice | Amount | Confirmed by | Date | Note |",
    "| --- | --- | ---: | --- | --- | --- |",
]
for c in corrections:
    lines.append(
        f"| {c['payment_id']} | {c['invoice_no']} | {money(amount(c['amount']))} | "
        f"{c['confirmed_by']} | {c['date']} | {c['note']} |"
    )

lines += ["", "## Needs a person", ""]
if unallocated:
    ids = ", ".join(p["payment_id"] for p, _ in unallocated)
    lines.append(f"- Contact the payers of the unallocated payments within 5 working days (policy 8.2): {ids}.")
for inv, left, days in disputed:
    lines.append(
        f"- {inv['invoice_no']} ({name_of[inv['customer_id']]}, {money(left)}) is disputed; "
        "no reminder until it is settled (policy 6.2)."
    )
if holds:
    lines.append("- Rosa to approve or refuse the proposed holds above (policy 4.3).")
if final_notice:
    lines.append("- Rosa to sign and send the final notices above, after reading each one.")
lines.append(
    f"- {len(corrections)} correction rows were applied, each confirmed by a named person."
)

lines += ["", "---", "", "Draft. Nothing has been sent.", ""]

REPORT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {REPORT}")
print(f"Total open {money(total_open)}; unallocated "
      f"{money(sum((left for _, left in unallocated), Decimal('0.00')))}")
