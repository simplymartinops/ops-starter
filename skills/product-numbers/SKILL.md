---
name: product-numbers
description: "Work out a product's cost per unit, margin, break-even or the effect of a price change from a numbers file, with the maths done by a script. Use for businesses that sell products."
---

# Product numbers

A planning tool, not accounting. It answers four questions for a business that sells products:
- What does one unit cost to make and sell?
- What is kept on each one (margin)?
- How many must be sold a month to cover fixed costs (break-even)?
- What happens if the price changes?

It does not price services, hourly work or packages of time. For a service business, ask the owner how they want to work it out.

## The rules

1. **Every number comes from numbers.json.** Never from memory, never estimated in prose, never a competitor's figure. A missing number is `null` in the file and is asked for as `{CONFIRM}`; it is never filled in.
2. **The maths runs in the script** (`scripts/numbers.py`). The reply gives the script's results and says which file and date they came from. Do not do the sums in your head or in the reply.
3. **The owner decides prices.** The AI shows what a price does; it never sets one.
4. **Not tax or accounting advice.** Sales tax, income tax, deductions, how to book anything: "ask your accountant."
5. **A price shown to the public must match the file.** Some places require a shown price to include every mandatory fee; look up your own area's rule at its official source and record it in checklist.md.
6. **Business numbers stay in the business's own folder.** They do not go into shared files or another business's folder. tasks.md says only "pricing done", not the prices.

## How to run it

1. Find the business's `numbers.json`. If there is none, make one from `reference/numbers-file.md` and fill it only with figures the owner gives. `reference/sample-numbers.json` shows the shape with an invented business.
2. Run it (needs Python 3, nothing to install):
   - All products: `python3 scripts/numbers.py numbers.json`
   - A price change: `python3 scripts/numbers.py numbers.json --product "Exact product name" --new-price 13.50`
3. Report the output (see below).
4. If a figure is wrong or out of date, the owner corrects it, the `updated` date changes, and the script runs again.

Per product the script prints: price, any mandatory fees, what the seller takes in, cost per unit (with payment and platform fees), margin and margin %, and break-even units a month if it were the only product. If every product has `expected_units_per_month`, it also prints the monthly total after fixed costs. With `advertised_price`, it says whether the shown price matches the file's price plus every mandatory fee charged to the customer. Missing figures are listed under `{CONFIRM}`.

## What the answer looks like

- The figures, to the cent, with the numbers file's date.
- One sentence in plain words ("at this price you keep a bit over half of each sale; you need about 75 a month to cover fixed costs").
- For a price change: the change in margin per unit, the new break-even, and the monthly effect at the same volume, with the reminder that volume may not stay the same.
- Anything missing, marked `{CONFIRM}`, with the question to ask the owner.
- If a public price is involved: whether it matches the file.
- The closing line: planning figures only; tax questions, ask your accountant.

## Limits to say out loud

- A planning model. It ignores waste, returns, discounts and coupons unless the owner puts them in as costs.
- Break-even per product assumes all fixed costs sit on that one product. The monthly total uses the owner's own volume estimates.
- Payment fees are entered per order but worked per unit; for multi-unit orders the true fee per unit is lower.
- It does not file, book or forecast anything.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
