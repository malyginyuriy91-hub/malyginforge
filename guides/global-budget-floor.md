# Global 2.0 budget planning: how far can you cut before a required project fails?

Inside Malygin Dynamics • Decision Lab • Fictional exercise

A team must deliver Water ($120,000) and Power ($140,000). Its original budget is $500,000. **The largest feasible cut is 48%.** A 50% cut leaves a $10,000 shortfall even if every optional activity is cancelled.

[Watch Global 2.0 test both budget cuts · 30 seconds](https://youtube.com/shorts/Pp9tetpFYXs)

[Try the budget calculator and select “Load the 50% cut from the video”](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/global-budget-survival?utm_source=github&utm_medium=guide&utm_campaign=global-budget-floor#try-budget)

## Reproduce the decision with five rows

The video shows Global 2.0 RC5.22 Rev.7.1, an archived desktop build that is no longer for sale. You can reproduce the arithmetic in a spreadsheet. Paste the CSV into columns A–D starting at A1. The last column marks mandatory work.

```csv
project,cost,points,required
Water,120000,90,1
Training,90000,65,0
Power,140000,105,1
Survey,50000,35,0
Logistics,100000,60,0
```

Enter `=SUMIF(D2:D6,1,B2:B6)` to total the mandatory costs. For each cut, multiply $500,000 by the percentage left and compare it with the required total.

| Cut | Available | Required | Shortfall | Outcome |
|---:|---:|---:|---:|---|
| 50% | $250,000 | $260,000 | $10,000 | No feasible selection |
| 48% | $260,000 | $260,000 | $0 | Water and Power, 195 points |

The result follows from 1 − 260,000 ÷ 500,000 = 0.48. Changing the points cannot solve a funding gap. Ask who has authority to change the scope or budget before revising the mandatory flags.

## What changes if Power is optional?

Set the last field on the Power line to 0. At a 50% cut, Water and Training now fit for $210,000. The remaining $40,000 cannot fund the smallest remaining project. The model treats projects as independent and indivisible. Document dependencies separately.

[Explore the product guide](../PRODUCTS.md)
