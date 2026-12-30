# One shipment, five days late. Why did two teams calculate different costs?

*Inside Malygin Dynamics · Operations research note · 30 December 2026*

Purchasing sees a $100,000 invoice. Treasury sees a $20,000 deposit and an $80,000 balance due later. Both teams use 12% simple annual interest and a 365-day year. One reports $164.38 in extra interest. The other reports $85.48.

The difference is **when the money was borrowed**. In this fictional case the buyer would normally repay the loan on arrival. A delay extends borrowing for five days. The lender advances the remaining $80,000 at the start of day four of the delay.

| Days during delay | Outstanding principal | Dollar-days | Interest |
|---|---:|---:|---:|
| 1–3 | $20,000 | 60,000 | $19.73 |
| 4–5 | $100,000 | 200,000 | $65.75 |
| Total | | 260,000 | **$85.48** |

Multiply 260,000 by 0.12 and divide by 365. Financing the full invoice for all five days would add 240,000 dollar-days, explaining the **$78.90 difference**. If the balance were drawn only on arrival, the deposit alone would cost $32.88 over the delay.

## The question to ask before approving the estimate

**Which payment dates move with the shipment, and which stay fixed?** Check the loan drawdown and repayment dates against the original plan. If the borrowing period stays unchanged, a later arrival may add zero interest. Storage, lost production and penalties require separate evidence.

## Reproduce the calculation

Run [the Python example](../examples/staged_funding.py) with Python 3.8 or later. It uses only the standard library. Or use the [Malygin Dynamics delay calculator](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/global-2-market-analysis?utm_source=github&utm_medium=organic&utm_campaign=global20_launch&utm_content=staged_funding_calc#delay) twice, once per row. Keep the rate at 12%. For other cases, round only the final total.

## Where Global 2.0 fits

Malygin Dynamics develops commercial software and custom applications for engineering, operations and analytics. Our Impact Intelligence Global 2.0 Operations report provides historical country data for comparing clearance times. A survey average cannot establish the borrowing dates for an individual order. The calculation above is an independent worked example.

[Review Global 2.0 RC5.22 Rev.7.1 on Gumroad · $199](https://malyginyuriy.gumroad.com/l/clils?utm_source=github&utm_medium=organic&utm_campaign=global20_launch&utm_content=staged_funding_note) · [Company profile](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/company)
