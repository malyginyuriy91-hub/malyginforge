# Malygin Dynamics | Worked software examples

What changes a decision even when the total looks right? Try three short checks with fictional records. Each one includes a result you can verify independently.

Malygin Dynamics builds software for project engineers, small businesses and data analysts. **Malygin Forge** is our private AI system under development. This public repository contains standalone examples only. It provides no access to Forge, customer records or commercial software source code.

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

## Run locally

With Python 3.9 or newer, run these commands from the repository root. Both examples use the standard library and need no API credentials.

```sh
python examples/market_weights.py
python examples/repair_balance.py
```

## Explore more workflows

[Find software by task and budget](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/find-software?utm_source=github&utm_medium=readme&utm_campaign=worked_examples) · [Interactive exercises on Hugging Face](https://huggingface.co/spaces/MalyginDynamics/product-demos) · [Video demonstrations](https://www.youtube.com/@malygindynamics) · [About Malygin Dynamics](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/company?utm_source=github&utm_medium=readme&utm_campaign=worked_examples)

For a custom workflow, [describe the input and expected output](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/custom-order?utm_source=github&utm_medium=readme&utm_campaign=worked_examples). Use fictional examples and keep private business data out of public issues.
