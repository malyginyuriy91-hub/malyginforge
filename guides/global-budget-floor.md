# Global 2.0 budget planning: how far can you cut before a required project fails?

Inside Malygin Dynamics • Decision Lab • Fictional exercise

A team must deliver Water ($120,000) and Power ($140,000). Its original budget is $500,000. **The largest feasible cut is 48%.** A 50% cut leaves a $10,000 shortfall even if every optional activity is cancelled.

[Watch Global 2.0 test both budget cuts · 30 seconds](https://youtube.com/shorts/Pp9tetpFYXs)

[Try the budget calculator and select “Load the 50% cut from the video”](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/global-budget-survival?utm_source=github&utm_medium=guide&utm_campaign=global-budget-floor#try-budget)

## Reproduce the test in Global 2.0

Open Decision Lab → Budget survival in Global 2.0 RC5.22 Rev.7.1. Set the original budget to 500000. Replace the project list with this CSV. The last column marks mandatory work.

```csv
project,cost,points,required
Water,120000,90,1
Training,90000,65,0
Power,140000,105,1
Survey,50000,35,0
Logistics,100000,60,0
```

Run Calculate twice and compare the results.

| Cut | Available | Required | Shortfall | Outcome |
|---:|---:|---:|---:|---|
| 50% | $250,000 | $260,000 | $10,000 | No feasible selection |
| 48% | $260,000 | $260,000 | $0 | Water and Power, 195 points |

The result follows from 1 − 260,000 ÷ 500,000 = 0.48. Changing the points cannot solve a funding gap. Ask who has authority to change the scope or budget before revising the mandatory flags.

## What changes if Power is optional?

Set the last field on the Power line to 0. At a 50% cut, Water and Training now fit for $210,000. The remaining $40,000 cannot fund the smallest remaining project. The model treats projects as independent and indivisible. Document dependencies separately.

[Review Malygin Dynamics Global 2.0 RC on Gumroad](https://malyginyuriy.gumroad.com/l/clils?utm_source=github&utm_medium=article&utm_campaign=required_budget) · [Explore the product guide](../PRODUCTS.md)
