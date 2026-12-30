# When is a $300 higher supplier quote cheaper?

**Inside Malygin Dynamics · Procurement and market analysis**

Supplier B charges $300 more than A and promises delivery ten days sooner. If each day saved also shortens financing on $100,000 at 12% simple annual interest, B costs **$28.77 less**. A single day of slippage reverses the decision.

[Download the three fictional quotes as CSV](../examples/supplier_delivery_case.csv) or use the figures below. All amounts are USD on the same tax basis. The CSV is a reference sheet for manual entry.

## Which offers belong in the comparison?

| Supplier | Base | Freight | Scope allowance | Comparable quote | Extra days |
|---|---:|---:|---:|---:|---:|
| A | 97,600 | 1,450 | 950 | 100,000 | 14 |
| B | 100,300 | 0 | 0 | 100,300 | 4 |
| C | 97,400 | 500 | Unknown | Pending | 7 |

C has the lowest base price. Its supplier has yet to confirm the scope. Treating the blank allowance as zero would put C first without knowing what the buyer will receive.

In [Tender Studio v2.0 RC1](https://malyginyuriy.gumroad.com/l/atvvu?utm_source=github&utm_medium=guide&utm_campaign=supplier_delivery&utm_content=scope), enter one package, mark C incomplete and compare the two complete quotes. A leads by $300. Ask C to confirm the missing work and price before including it in the ranking.

## How much is a day worth?

Assume the same $100,000 working-capital draw for both offers. The buyer pays any difference from cash. Both delays are measured from the same planned delivery date.

[Open the free Malygin Dynamics shipment calculator](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/global-2-market-analysis?utm_source=github&utm_medium=guide&utm_campaign=supplier_delivery&utm_content=calculator). Enter 100000, 12 and 14. Repeat with 4, then 5. Add each interest estimate to the corresponding comparable quote outside the calculator.

| Scenario | Extra interest | Quote plus interest |
|---|---:|---:|
| A, 14 days | $460.27 | $100,460.27 |
| B, 4 days | $131.51 | $100,431.51 |
| B, 5 days | $164.38 | $100,464.38 |

The ten-day saving is $100,000 × 0.12 × 10 ÷ 365 = $328.77. Subtract the $300 premium to get $28.77. Round only after calculating the difference. Subtracting the displayed totals can differ by one cent.

**What if B arrives one day later?** Nine days save $295.89. A now leads by $4.11. If the loan has a fixed maturity regardless of delivery, the interest saving is zero. Ask the supplier which date is guaranteed and check the financing terms before awarding the order. Storage, penalties and lost sales are outside this example.

[Inspect the standalone Python calculation](../examples/shipment_premium.py)

## Which Malygin Dynamics product fits the next decision?

- **Market screening and scenarios.** [Global 2.0 RC, $199](https://malyginyuriy.gumroad.com/l/clils?utm_source=github&utm_medium=guide&utm_campaign=supplier_delivery&utm_content=market_scenarios) combines country comparisons with scenario tools. It runs locally in desktop Chrome or Edge. Coverage varies by indicator and year.
- **Country reporting.** [Impact Intelligence Global, $99](https://malyginyuriy.gumroad.com/l/hffrwa?utm_source=github&utm_medium=guide&utm_campaign=supplier_delivery&utm_content=country_brief) compares up to four economies and two years for a country brief.
- **Payment checks after delivery.** [Sheet Check, free](https://malyginyuriy.gumroad.com/l/culjrx?utm_source=github&utm_medium=guide&utm_campaign=supplier_delivery&utm_content=payment_check) groups split payments by invoice reference. Enter zero on Gumroad to download. [Invoice Intelligence](https://malyginyuriy.gumroad.com/l/rwdko?utm_source=github&utm_medium=guide&utm_campaign=supplier_delivery&utm_content=allocation) addresses supplier reconciliation when equal closing balances hide different payment allocations.

These are separate tools. The example transfers figures manually. All suppliers and figures are fictional.

[More worked examples by Malygin Dynamics](../README.md)
