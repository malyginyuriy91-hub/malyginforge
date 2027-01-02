# How to check duplicate repair receipts in Python before quoting a balance

*Inside Malygin Dynamics · Workshop Studio · A fictional repair order in USD*

The till shows two $175 entries. The technician remembers taking one payment. Before you call the customer, check the receipt references against the original payment records.

## Reconcile one repair order

The repair costs **$840**. A $240 deposit leaves $600 due. Receipt **POS-84** records $175, bringing the balance down to **$425**.

Each row below starts from that same $425 balance. Try one row at a time.

| Next record | What the original receipts confirm | Balance due |
|---|---|---:|
| POS-84 for $175 | The same payment appeared twice | $425 |
| POS-85 for $175 | The customer made a second payment for the same amount | $250 |
| POS-85 for $425 | The customer paid the outstanding balance | $0 |
| POS-84 for $170 | The amounts disagree for one reference | Pause and verify |

Adding every row understates the first balance by $175. Dropping every repeated amount overstates the second by $175. The amount alone cannot tell you which happened.

[Watch the Workshop Studio web exercise on YouTube](https://www.youtube.com/shorts/ecolp9nfcAY). It shows the repeated reference and the final payment. The other two cases are extra checks for the Python example.

## Reproduce the five checks

From the repository root, save the code as `check_receipts.py` and run `python3 check_receipts.py`. It uses the existing [repair balance function](../examples/repair_balance.py) and the Python standard library. Use Python 3.9 or later with assertions enabled.

```python
from examples.repair_balance import outstanding

paid = [("deposit", "240"), ("POS-84", "175")]
assert outstanding("840", paid) == 425
assert outstanding("840", paid + [("POS-84", "175")]) == 425
assert outstanding("840", paid + [("POS-85", "175")]) == 250
assert outstanding("840", paid + [("POS-85", "425")]) == 0

try:
    outstanding("840", paid + [("POS-84", "170")])
except ValueError as error:
    assert "Conflicting amounts" in str(error)
else:
    raise AssertionError("A conflicting receipt needs review")

print("All five checks passed.")
```

This example assumes that each reference identifies one payment within this repair order. If two tills can issue the same receipt number, verify the till and transaction date as well. A new reference by itself does not prove that money changed hands.

## Try it at the counter

In the [free browser exercise](https://malygin-material-deadline.pale-amber-7944.chatgpt.site/workshop), change the default amount to **175**. Record **POS-84** twice. The balance should stay at **$425** after the second attempt. Enter **425** with **POS-85** to close the example. Use fictional data only.

[Workshop Studio 0.8.0](https://malyginyuriy.gumroad.com/l/gqdjyb?utm_source=github&utm_medium=guide&utm_campaign=repair_receipts&utm_content=pos84_balance_01) is the desktop tool for a single local user. It tracks repair orders, parts and labour, and exports payment history as CSV. The desktop form uses cumulative additional payments, so the final additional-payment total in this example is **$600** ($175 + $425), with the $240 deposit recorded separately. Each change requires a unique reference. The software does not process payments.
