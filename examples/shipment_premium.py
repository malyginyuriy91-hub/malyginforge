"""Compare a freight premium with interest saved. Fictional example, Python 3.9+."""
from decimal import Decimal, ROUND_CEILING


def compare(principal, annual_percent, days_saved, premium):
    amount, rate, days, fee = map(
        lambda x: Decimal(str(x)), (principal, annual_percent, days_saved, premium)
    )
    if not all(x.is_finite() for x in (amount, rate, days, fee)):
        raise ValueError("Use finite values.")
    if min(amount, rate, days, fee) < 0 or days != int(days):
        raise ValueError("Use nonnegative inputs and whole days.")
    daily = amount * rate / 36500
    threshold = (fee / daily).to_integral_value(rounding=ROUND_CEILING) if daily else (
        None if fee else Decimal(0)
    )
    return daily * days, daily * days - fee, threshold


if __name__ == "__main__":
    print("Days saved | Interest saved | Net after $300 premium")
    for days in (5, 9, 10, 14):
        saved, net, threshold = compare(100000, 12, days, 300)
        print(f"{days:10} | {saved:14.2f} | {net:+.2f}")
    print(f"First whole day covering the premium: {threshold}")
