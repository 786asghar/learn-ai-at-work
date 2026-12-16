"""Build Copperleaf's month-end receivables report. Draft only: sends nothing.

Follows instructions.md in this folder.
Usage: python build_report.py YYYY-MM-DD   (the run date)
"""
import csv
import re
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # repo root: month-end -> work -> step-09 -> root
FILES = {
    "invoices": ROOT / "copperleaf/invoices.csv",
    "payments": ROOT / "copperleaf/payments-week-44.csv",
    "customers": ROOT / "copperleaf/customers.csv",
    "policy": ROOT / "copperleaf/policies/credit-and-collections-policy.md",
    "corrections": HERE / "corrections.csv",
}
OUT = HERE / "october-report.md"

# Not read from the policy yet. Set these from policy 4.1 and 5.1 before relying
# on the hold and final-notice sections; the script flags any left unset.
HOLD_DAYS = None             # 4.1: days overdue that trigger a hold
HOLD_WHEN_OVER_LIMIT = None  # 4.1: True if balance over credit limit triggers one
FINAL_NOTICE_FROM, FINAL_NOTICE_TO = 45, 59  # 5.1: 45-day stage, before the 60-day hold

BANDS = ["Not yet due", "1-30", "31-60", "61-90", "Over 90"]


def money(x):
    return f"{x:,.2f}"


def dec(s):
    return Decimal((s or "0").replace(",", ""))


def read(key, need):
    # Fail loudly on a renamed column rather than quietly reporting zeros.
    with open(FILES[key], newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = set(need) - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"{FILES[key].name}: missing columns {sorted(missing)}")
        return list(reader)


def band(days):
    for limit, name in ((0, BANDS[0]), (30, BANDS[1]), (60, BANDS[2]), (90, BANDS[3])):
        if days <= limit:
            return name
    return BANDS[4]


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return "\n".join(out + ["| " + " | ".join(map(str, r)) + " |" for r in rows])


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python build_report.py YYYY-MM-DD")
    run = date.fromisoformat(sys.argv[1])
    needs = []

    invoices = read("invoices", ["invoice_no", "customer_id", "due_date", "amount", "status"])
    payments = read("payments", ["payment_id", "customer_id", "reference", "amount"])
    customers = {r["customer_id"]: r for r in
                 read("customers", ["customer_id", "name", "credit_limit"])}
    corrections = defaultdict(list)
    for r in read("corrections", ["payment_id", "invoice_no", "amount"]):
        corrections[r["payment_id"]].append((r["invoice_no"], dec(r["amount"])))

    policy_text = FILES["policy"].read_text(encoding="utf-8")
    m = re.search(r"(?im)^.*\b(version|effective|last reviewed)\b.*$", policy_text)
    version = m.group(0).strip() if m else "version not stated"
    if not m:
        needs.append("The policy file states no version; the report cannot name one.")

    # Open means status open or disputed; paid invoices never reach the report.
    inv = {r["invoice_no"]: r for r in invoices if r["status"].lower() in ("open", "disputed")}
    bal = {n: dec(r["amount"]) for n, r in inv.items()}
    disputed = {n for n, r in inv.items() if r["status"].lower() == "disputed"}

    # Policy 8.1: exact match on payer, reference and amount, or a confirmed correction.
    # Anything else stays unallocated; a near miss is never matched by guesswork.
    unallocated, allocated_total = [], Decimal(0)
    for p in payments:
        pid, amt = p["payment_id"], dec(p["amount"])
        rows = corrections.get(pid)
        if rows:
            fits = sum(a for _, a in rows) == amt and all(n in bal and a <= bal[n] for n, a in rows)
            if fits:
                for n, a in rows:
                    bal[n] -= a
                allocated_total += amt
                continue
            needs.append(f"Correction for {pid} does not fit an open invoice or the payment "
                         "amount; not applied.")
        else:
            hits = [n for n in inv if inv[n]["customer_id"] == p["customer_id"]
                    and n == p["reference"] and bal[n] == amt]
            if len(hits) == 1:
                bal[hits[0]] -= amt
                allocated_total += amt
                continue
        unallocated.append(p)
    for pid in set(corrections) - {p["payment_id"] for p in payments}:
        needs.append(f"corrections.csv names payment {pid}, which is not in the payments file.")

    # Disputed invoices sit outside the bands, so they are summed separately.
    bands = dict.fromkeys(BANDS, Decimal(0))
    days_of, cust_bal = {}, defaultdict(Decimal)
    for n, b in bal.items():
        if b <= 0:
            continue
        cust_bal[inv[n]["customer_id"]] += b
        days_of[n] = (run - date.fromisoformat(inv[n]["due_date"])).days
        if n not in disputed:
            bands[band(days_of[n])] += b
    total_open = sum(b for b in bal.values() if b > 0)
    disputed_total = sum((bal[n] for n in disputed if bal[n] > 0), Decimal(0))
    unalloc_total = sum((dec(p["amount"]) for p in unallocated), Decimal(0))
    payments_total = sum((dec(p["amount"]) for p in payments), Decimal(0))

    # Independent sums, so a gap means a bug or bad data and not a rounding choice.
    ties = total_open == sum(bands.values()) + disputed_total
    ties_pay = payments_total == allocated_total + unalloc_total
    if not (ties and ties_pay):
        needs.append("Totals do not add up; do not use this report until checked.")

    def name(cid):
        if cid not in customers:
            needs.append(f"Customer {cid} is not in customers.csv.")
        return customers.get(cid, {"name": "(not in customers.csv)"})["name"]

    top = sorted(cust_bal.items(), key=lambda kv: -kv[1])[:5]
    top_rows = []
    for cid, b in top:
        lim = dec(customers.get(cid, {}).get("credit_limit"))
        top_rows.append([cid, name(cid), money(b), money(lim) if lim else "n/a",
                         f"{b / lim:.0%}" if lim else "n/a", "OVER" if lim and b > lim else ""])

    hold = []
    if HOLD_DAYS is None and HOLD_WHEN_OVER_LIMIT is None:
        needs.append("Policy 4.1 hold rule is not set in the script; hold list not produced.")
    else:
        for cid in cust_bal:
            late = any(days_of[n] >= HOLD_DAYS for n in days_of
                       if inv[n]["customer_id"] == cid and n not in disputed) if HOLD_DAYS else False
            lim = dec(customers.get(cid, {}).get("credit_limit"))
            over = bool(HOLD_WHEN_OVER_LIMIT and lim and cust_bal[cid] > lim)
            if late or over:
                hold.append([cid, name(cid), money(cust_bal[cid])])

    final = [[n, name(inv[n]["customer_id"]), days_of[n], money(bal[n])]
             for n in sorted(days_of) if n not in disputed
             and FINAL_NOTICE_FROM <= days_of[n] <= FINAL_NOTICE_TO]

    L = ["# October month-end receivables report", "", "**DRAFT, NOT SENT**", "",
         "## Sources", f"- Run date: {run.isoformat()}",
         *[f"- {k}: `{p.relative_to(ROOT)}`" for k, p in FILES.items()],
         f"- Policy version: {version}", "",
         f"## Total open\n{money(total_open)} (bands + disputed "
         f"{'tie' if ties else 'DO NOT TIE'})", "",
         "## By ageing band (as of run date, disputed excluded)",
         table(["Band", "Amount"], [[b, money(bands[b])] for b in BANDS]), "",
         f"## Disputed\n{money(disputed_total)}", "",
         f"## Unallocated payments\nTotal: {money(unalloc_total)}",
         table(["Payment", "Payer", "Reference", "Amount"],
               [[p["payment_id"], p["customer_id"], p["reference"], money(dec(p["amount"]))]
                for p in unallocated]), "",
         "## Five largest balances against credit limit",
         table(["ID", "Customer", "Balance", "Limit", "Used", ""], top_rows), "",
         "## Accounts meeting the hold rule (policy 4.1)",
         table(["ID", "Customer", "Balance"], hold) if hold else "None listed.", "",
         "## Invoices at the 45-day final-notice stage",
         table(["Invoice", "Customer", "Days overdue", "Amount"], final) if final else "None.", "",
         "## Needs a person", *([f"- {x}" for x in dict.fromkeys(needs)] or ["None"])]
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
