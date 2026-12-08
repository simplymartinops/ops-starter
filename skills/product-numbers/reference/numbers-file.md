# The numbers file: shape and rules

One file per business, named `numbers.json`, kept in that business's own folder. A worked example with an invented business: `sample-numbers.json`.

## Fields

| Field | What it is | Required |
|---|---|---|
| `updated` | Date the figures were last confirmed, YYYY-MM-DD | yes |
| `currency` | e.g. USD | yes |
| `fixed_costs_per_month` | Costs that do not change with units sold: rent, software, insurance. One key per cost | yes (may be empty) |
| `products[].name` | Product and variant, as sold | yes |
| `products[].price` | The price charged for one unit, before tax and actual postage | yes |
| `products[].units_per_batch` | Units one batch makes | yes |
| `products[].batch_costs` | Costs for one batch: materials, labour, anything bought per batch | yes |
| `products[].per_unit_costs.packaging_per_unit` | Packaging and labels for one unit | if any |
| `products[].per_unit_costs.shipping_paid_by_seller` | Shipping the seller pays per unit and does not charge on | if any |
| `products[].per_unit_costs.other_per_unit` | Any other cost per unit | if any |
| `products[].per_unit_costs.payment_fee_pct` and `payment_fee_fixed` | The payment processor's fee: percent of the amount taken, plus a fixed amount per order | if any |
| `products[].per_unit_costs.platform_fee_pct` | A marketplace or platform's percent fee | if any |
| `products[].mandatory_fees_charged_to_customer` | Any fee every buyer must pay on top of the price (handling, service). Leave out taxes, government fees, actual postage and optional extras | if any |
| `products[].advertised_price` | The price shown in ads, on the site, in the store | when a public price is checked |
| `products[].expected_units_per_month` | The owner's own estimate, for the monthly total only | optional |

## Rules

- **Every figure has a source the owner gave**: a receipt, an invoice, a supplier quote, the processor's fee page with its date. Note the source in facts.md if it is not obvious.
- **A figure that is not known is `null`.** The script lists it under {CONFIRM} and skips that product. Never put in a guess, an average from memory, or a competitor's number.
- **Fees are per order, the script works per unit.** If most orders hold several units, the fixed payment fee per unit is lower than the file shows. Say so when it matters; do not adjust silently.
- **Change `updated` every time a figure changes**, and keep the old file in version history or a dated copy.
- **Products only.** It does not price services, hourly work or packages of time.
- **Public prices:** some places require a shown price to include every mandatory fee; look up your own area's rule at its official source and record it in checklist.md. Put the shown price in `advertised_price` and the script flags a mismatch; it does not decide what the rule requires.
