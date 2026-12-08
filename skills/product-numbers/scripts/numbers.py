#!/usr/bin/env python3
"""Product numbers: cost per unit, margin, break-even, and what a price change does.

A planning tool, not accounting. Reads one project's numbers.json and prints the results.
Usage:
  python3 numbers.py numbers.json
  python3 numbers.py numbers.json --product "Name" --new-price 12.50
Every figure comes from the file. A missing or null figure is reported as {CONFIRM}, never filled in.
"""
import os
import sys

# This file is called numbers.py, which is also a standard-library module name.
# Drop this folder from the import path so the standard library wins.
_here = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [p for p in sys.path if os.path.abspath(p or ".") != _here]

import argparse
import json
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


def money(x):
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def num(value, where, missing):
    """Return a Decimal, or record a {CONFIRM} and return None."""
    if value is None or value == "":
        missing.append(where)
        return None
    try:
        return Decimal(str(value))
    except Exception:
        missing.append(f"{where} (not a number: {value!r})")
        return None


def total(section, where, missing):
    out = Decimal(0)
    ok = True
    for k, v in (section or {}).items():
        d = num(v, f"{where}.{k}", missing)
        if d is None:
            ok = False
        else:
            out += d
    return out if ok else None


def unit_economics(p, price, missing):
    name = p.get("name", "?")
    units = num(p.get("units_per_batch"), f"{name}.units_per_batch", missing)
    batch = total(p.get("batch_costs"), f"{name}.batch_costs", missing)
    u = p.get("per_unit_costs") or {}
    per_unit = {}
    for k in ("packaging_per_unit", "shipping_paid_by_seller", "other_per_unit"):
        if k in u:
            per_unit[k] = num(u[k], f"{name}.per_unit_costs.{k}", missing)
    fee_pct = Decimal(0)
    for k in ("payment_fee_pct", "platform_fee_pct"):
        if k in u:
            d = num(u[k], f"{name}.per_unit_costs.{k}", missing)
            if d is None:
                fee_pct = None
            elif fee_pct is not None:
                fee_pct += d
    fee_fixed = num(u.get("payment_fee_fixed", 0), f"{name}.per_unit_costs.payment_fee_fixed", missing)
    if None in (units, batch, fee_pct, fee_fixed, price) or None in per_unit.values() or units == 0:
        if units == 0:
            missing.append(f"{name}.units_per_batch is 0")
        return None
    extra = total(p.get("mandatory_fees_charged_to_customer"), f"{name}.mandatory_fees_charged_to_customer", missing)
    if extra is None:
        return None
    revenue = price + extra  # what the seller takes in per unit, before tax and actual postage
    fees = revenue * fee_pct / 100 + fee_fixed
    cost = batch / units + sum(per_unit.values(), Decimal(0)) + fees
    margin = revenue - cost
    pct = (margin / revenue * 100) if revenue else Decimal(0)
    return {"cost": cost, "fees": fees, "margin": margin, "pct": pct, "revenue": revenue, "extra": extra}


def all_in_check(p, missing):
    """Compare the shown price with the file's price plus every mandatory fee the customer must pay."""
    name = p.get("name", "?")
    fees = p.get("mandatory_fees_charged_to_customer") or {}
    if not fees and p.get("advertised_price") is None:
        return None
    extra = total(fees, f"{name}.mandatory_fees_charged_to_customer", missing)
    price = num(p.get("price"), f"{name}.price", [])
    if extra is None or price is None:
        return None
    all_in = price + extra
    shown = p.get("advertised_price")
    shown_d = num(shown, f"{name}.advertised_price", missing) if shown is not None else None
    return {"all_in": all_in, "shown": shown_d}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--product", help="product name for a price-change question")
    ap.add_argument("--new-price", help="the price to test for --product")
    a = ap.parse_args()
    if bool(a.product) != bool(a.new_price):
        sys.exit("--product and --new-price go together")

    with open(a.file, encoding="utf-8") as f:
        d = json.load(f)
    missing = []
    for k in ("updated", "currency"):
        if not d.get(k):
            missing.append(k)
    if not d.get("products"):
        sys.exit("No products in the file. Add at least one product from reference/numbers-file.md.")
    cur = d.get("currency", "{CONFIRM: currency}")
    fixed = total(d.get("fixed_costs_per_month"), "fixed_costs_per_month", missing)
    print(f"Numbers file: {a.file} · updated {d.get('updated', '{CONFIRM: date}')} · currency {cur}")
    print(f"Fixed costs per month: {money(fixed) if fixed is not None else '{CONFIRM}'}")
    print()

    names = [p.get("name") for p in d.get("products", [])]
    if a.product and a.product not in names:
        sys.exit(f"No product named {a.product!r}. Products: {names}")

    monthly_contribution = Decimal(0)
    have_volume = True
    for p in d.get("products", []):
        name = p.get("name", "?")
        price = num(p.get("price"), f"{name}.price", missing)
        r = unit_economics(p, price, missing)
        if r is None:
            print(f"{name}: cannot work out (missing figures, see {{CONFIRM}} list)")
            have_volume = False
            if a.product == name:
                print("    price change not worked out: fill the {CONFIRM} figures first")
            continue
        if r["margin"] <= 0:
            be = "never (sells at a loss or break-even per unit)"
        elif fixed is None:
            be = "{CONFIRM: fixed costs per month}"
        else:
            be = f"{(fixed / r['margin']).to_integral_value(rounding='ROUND_CEILING')} units a month if it were the only product"
        flag = "  WARNING: SELLS AT A LOSS" if r["margin"] <= 0 else ""
        takes = f" + mandatory fees {money(r['extra'])} = takes in {money(r['revenue'])}" if r["extra"] else ""
        print(f"{name}: price {money(price)}{takes} · cost per unit {money(r['cost'])} (fees {money(r['fees'])}) · "
              f"margin {money(r['margin'])} ({r['pct'].quantize(Decimal('0.1'))}%){flag}")
        print(f"    break-even: {be}")
        vol = p.get("expected_units_per_month")
        if vol is None:
            have_volume = False
        else:
            v = num(vol, f"{name}.expected_units_per_month", missing)
            if v is None:
                have_volume = False
            else:
                monthly_contribution += r["margin"] * v
        chk = all_in_check(p, missing)
        if chk:
            line = f"    price including mandatory fees (price + mandatory fees charged to the customer): {money(chk['all_in'])}"
            if chk["shown"] is not None:
                ok = chk["shown"] == chk["all_in"]
                line += f" · advertised {money(chk['shown'])} · " + ("matches" if ok else "WARNING: DOES NOT MATCH the numbers file (price plus every mandatory fee). Ask the owner which is right; do not change either.")
            print(line)
        if a.product == name:
            newp = num(a.new_price, "--new-price", missing)
            n = unit_economics(p, newp, missing)
            if n:
                nbe = "never" if n["margin"] <= 0 else "{CONFIRM: fixed costs per month}" if fixed is None else \
                    f"{(fixed / n['margin']).to_integral_value(rounding='ROUND_CEILING')} units a month"
                print(f"    AT NEW PRICE {money(newp)}: margin {money(n['margin'])} ({n['pct'].quantize(Decimal('0.1'))}%) · "
                      f"change {money(n['margin'] - r['margin'])} per unit · break-even {nbe}")
                if vol is not None and num(vol, "", []) is not None:
                    print(f"    at the same {vol} units a month: contribution changes by "
                          f"{money((n['margin'] - r['margin']) * Decimal(str(vol)))} a month (volume may not stay the same)")

    print()
    if have_volume and fixed is not None:
        profit = monthly_contribution - fixed
        print(f"At the expected units per month: contribution {money(monthly_contribution)} · "
              f"after fixed costs {money(profit)} a month" + ("  WARNING: BELOW FIXED COSTS" if profit < 0 else ""))
    else:
        print("Monthly total: not worked out (fixed costs are {CONFIRM}, a product could not be worked out, or expected_units_per_month is missing)")
    if missing:
        print()
        print("{CONFIRM} — ask the owner for:")
        for m in dict.fromkeys(missing):
            if m:
                print(f"  - {m}")
    print()
    print("Planning figures only, not accounting or tax advice. Tax questions: ask your accountant.")


if __name__ == "__main__":
    main()
