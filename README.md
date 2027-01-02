# Malygin Dynamics | Worked software examples

What changes a decision even when the total looks right? Try four short checks with fictional records. Each one includes a result you can verify independently.

[Malygin Dynamics](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/company) develops commercial software and custom applications for engineering, operations and data analysis. Our portfolio includes Impact Intelligence Global for country and market analysis, RFI software for construction teams, Workshop Studio for repair businesses and Sheet Check for spreadsheet review.

[Find software by task](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/find-software) · [Run six interactive examples](https://huggingface.co/spaces/MalyginDynamics/product-demos)

**Malygin Forge** is our private AI system under development. This public repository contains standalone examples only. It provides no access to Forge, customer records or commercial software source code.

## Inside Malygin Dynamics

[Watch What Changed? · 1 min 31 sec](https://www.youtube.com/watch?v=S0qHtAcrTrk) — A revised drawing adds 27 square metres. Follow the change from quantity takeoff to a contract decision, then see how the same question applies to payments and country data.

[Four branches, four rows. Why are only two branches current?](guides/dashboard-coverage.md) Run the SQLite example to spot a missing site even when the row count looks right.

[Which client pays faster?](guides/payment-days.md) Compare two AED 4,800 invoices in Excel. Moving one receipt by a day flips the ranking without changing the year-end balance.

[Why did two teams price the same shipment delay at $164.38 and $85.48?](guides/staged-shipment-funding.md) Reconcile the loan dates with a five-day example and runnable Python code.

[Six construction RFI decisions](guides/construction-rfi.md) · Two late replies affect one activity. Does a three-day wait plus a one-day wait mean four days lost? Check the schedule example, then try the five related cases.

[Browse the software catalog by task](PRODUCTS.md) · [Global 2.0 budget limits](guides/global-budget-floor.md) · [Tender Studio freight comparison](guides/tender-studio-freight.md)

[When is a $300 higher supplier quote cheaper?](guides/supplier-quote-vs-delivery-cost.md) Compare three fictional offers, handle a missing scope allowance and see why a one-day slip changes the winner. Includes [sample quotes in CSV](examples/supplier_delivery_case.csv) and a free calculator.

## 1. When does a market ranking reverse?

A team is choosing between two fictional markets. Market A scores 80 for growth and 35 for internet use. Market B scores 55 and 75. The two weights must add up to 100%.

| Growth weight | Internet use weight | A | B | Leader |
|---:|---:|---:|---:|:---|
| 55% | 45% | 59.75 | 64.00 | B |
| 60% | 40% | 62.00 | 63.00 | B |
| 65% | 35% | 64.25 | 62.00 | A |

The lead switches at a growth weight of 40/65, about 61.54%. Ask who chose the weights before dropping either market. These scores illustrate a method and say nothing about actual countries.

[Run the market calculator](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/market-selection-weights?utm_source=github&utm_medium=readme&utm_campaign=worked_examples) · [Read the Python example](examples/market_weights.py) · [Compare Global editions](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/global-2-market-analysis?utm_source=github&utm_medium=readme&utm_campaign=worked_examples#editions)

## 2. Can a repeated receipt erase a real balance?

On a $180 repair, the deposit is $60. A second payment of $40 arrives twice under the same receipt ID. Counting every row leaves $40 due. Counting each receipt once leaves **$80 due**.

Change only the last receipt ID to a new one. If it represents a separate genuine payment, $40 is now correct. If the same ID has two different amounts, the example raises an error so the records can be reviewed.

[Try the Workshop Studio exercise](https://malygin-demos.pale-amber-7944.chatgpt.site/?p=gqdjyb&src=github) · [Read the Python example](examples/repair_balance.py)

## 3. Two sheets agree. Which reference is wrong?

[Watch the $60 payment error on YouTube](https://www.youtube.com/shorts/dWvOAjmXY-s) or try it below with two small tables.

Paste these two tab-separated blocks into the invoice and payment fields of Sheet Check. Use one currency and omit headers.

**Invoice**

```text
A17	240
```

**Payments**

```text
A17	180
A71	60
```

Both totals are $240. A17 is $60 short, while A71 has a payment without a matching invoice. Check the original receipt. For this exercise, change A71 to A17 and compare again. Both flags disappear.

[Watch the check and get the free tool](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/free-tools?utm_source=github&utm_medium=readme&utm_campaign=worked_examples#sheet-check)

## 4. Is faster shipping worth an extra $300?

A supplier offers to shorten delivery by nine days for $300. Your team finances a $100,000 shipment at 12% simple annual interest. Suppose every day saved also shortens the financing period by one day. Does the offer cover its cost?

| Days saved | Interest saved | After the $300 premium |
|---:|---:|---:|
| 5 | $164.38 | −$135.62 |
| 9 | $295.89 | −$4.11 |
| 10 | $328.77 | +$28.77 |
| 14 | $460.27 | +$160.27 |

**Ten whole days** cover the premium on interest alone. Divide $300 by the daily interest of $100,000 × 0.12 ÷ 365 and round the result up. The example rounds money only for display.

Ask when financing actually ends. If the loan runs to a fixed maturity regardless of delivery, the interest saving could be zero. Separately check storage fees, stockouts and late-delivery penalties.

[Try the Global 2.0 shipment calculator](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/global-2-market-analysis?utm_source=github&utm_medium=readme&utm_campaign=freight_premium) and enter 9 or 10 extra days. The calculator shows interest only. [Run the companion example](examples/shipment_premium.py) to subtract the premium and find the first break-even day.

## Run locally

With Python 3.9 or newer, run these commands from the repository root. All three scripts use the standard library and need no API credentials.

```sh
python examples/market_weights.py
python examples/repair_balance.py
python examples/shipment_premium.py
```

## Which tools do you actually need?

A shop already tracks invoices but needs customer follow-ups and stock control. Local CRM Studio ($39) and Inventory & Stock Manager ($19) cost $58 together. The Small Business Management Suite costs $59 and also includes CSV Data Quality Studio and Freelancer Invoice & Payment Tracker. If the shop needs the CSV check too, the three individual tools cost $83. The suite saves $24 in that case. Each tool stores its own data.

[Compare your selection across five bundles](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/bundle-calculator?utm_source=github&utm_medium=guide&utm_campaign=bundle_fit&utm_content=shop). Prices checked December 30, 2026. Check the listed versions before buying.

## Why does one extra centimetre matter at dispatch?

A 4 kg parcel in a 40 × 30 × 20 cm carton has a dimensional weight of 4.8 kg with a divisor of 5,000 cm³/kg. Increase the height to 21 cm and the result is 5.04 kg. With the higher of gross and dimensional weight rounded up in half-kilo steps, the chargeable weight jumps from **5 to 5.5 kg**.

[Try the two-carton example](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/parcel-weight-scenarios?utm_source=github&utm_medium=guide&utm_campaign=carton_step). Uncheck the fit assumption to see why a smaller carton needs a physical check before it can be ranked. Use your own carrier's measurement rules for a real shipment.

## When does a correct stock total hide a location error?

*31 December 2026 · E-commerce and inventory control · Fictional example*

A merchant exports inventory before and after a catalogue update. SKU 0017 still has 20 units in total. Can the team conclude that nothing changed?

| SKU | Location | Before | After | Change |
|---|---|---:|---:|---:|
| 0017 | East | 12 | 8 | −4 |
| 0017 | West | 8 | 12 | +4 |
| Total | | 20 | 20 | 0 |

The overall count is unchanged, but the location-level differences need checking. They could reflect a legitimate transfer, a delayed posting or an export error; the comparison alone cannot decide.

Preserve the original exports. Treat SKU as text (including leading zeros). Use SKU + Location as a combined key only if it uniquely identifies each row; otherwise resolve or aggregate duplicates according to your business rules first. Compare the same inventory status and snapshot cut-off. Check movement records before correcting stock.

To reproduce, save these fictional tables as UTF-8 CSV (import SKU as text in Excel).

Before:
```csv
SKU,Location,Quantity
0017,East,12
0017,West,8
```
After:
```csv
SKU,Location,Quantity
0017,East,8
0017,West,12
```

[Data Migration Preflight 0.15 · US$29, requirements and purchase](https://malyginyuriy.gumroad.com/l/bqajn?utm_source=github&utm_medium=referral&utm_campaign=md_growth_202701_bqajn&utm_content=stock_location_delta_20261231) supports CSV or single-sheet XLSX comparisons using up to four key columns. Choose SKU and Location as matching keys and compare Quantity. This is a suggested workflow based on the documented features, not a recorded test of the delivered app. Preflight does not connect to Shopify, restore inventory or decide whether a change was authorised. Requires Python 3.11 or 3.12, Tk and dependencies; current listing documents Linux testing with synthetic data. Review requirements before buying and do not import this exercise into a live shop.

## Explore more workflows

[Find software by task and budget](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/find-software?utm_source=github&utm_medium=readme&utm_campaign=worked_examples) · [Interactive exercises on Hugging Face](https://huggingface.co/spaces/MalyginDynamics/product-demos) · [Video demonstrations](https://www.youtube.com/@malygindynamics) · [About Malygin Dynamics](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/company?utm_source=github&utm_medium=readme&utm_campaign=worked_examples)

For a custom workflow, [describe the input and expected output](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/custom-order?utm_source=github&utm_medium=readme&utm_campaign=worked_examples). Use fictional examples and keep private business data out of public issues.
