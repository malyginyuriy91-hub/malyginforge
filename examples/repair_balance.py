"""Run with Python 3.9+ using python examples/repair_balance.py
Interactive walkthrough and full version:
https://malygin-demos.pale-amber-7944.chatgpt.site/?p=gqdjyb&src=github
Use Submit your case for an adaptation with fictional data.
"""
from decimal import Decimal


def outstanding(total, receipts):
    """Deduplicate receipt IDs and flag conflicting amounts."""
    posted = {}
    for reference, amount in receipts:
        value = Decimal(amount)
        if not reference or not value.is_finite() or value < 0:
            raise ValueError("Invalid receipt")
        if reference in posted and posted[reference] != value:
            raise ValueError("Conflicting amounts for receipt " + reference)
        posted[reference] = value
    return Decimal(total) - sum(posted.values())


if __name__ == "__main__":
    payments = [("deposit", "60"), ("receipt-2", "40"), ("receipt-2", "40")]
    balance = outstanding("180", payments)
    assert balance == Decimal("80")
    print(f"Open balance: USD {balance:.2f}")
