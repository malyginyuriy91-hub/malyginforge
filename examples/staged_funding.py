"""Reproduce the fictional Inside Malygin Dynamics staged shipment example."""
from fractions import Fraction

def cost(stages, annual_rate_bps=1200):
    """Each stage is (outstanding USD, extra days), with no overlapping days."""
    if type(annual_rate_bps) is not int or annual_rate_bps < 0:
        raise ValueError("Expected nonnegative integer basis points")
    exposure = 0
    for amount, days in stages:
        if any(type(x) is not int or x < 0 for x in (amount, days)):
            raise ValueError("Use nonnegative whole dollars and days")
        exposure += amount * days
    return Fraction(exposure * annual_rate_bps, 365 * 10000)

if __name__ == "__main__":
    full = cost([(100000, 5)])
    staged = cost([(20000, 3), (100000, 2)])
    deposit = cost([(20000, 5)])
    for label, result in [("Full", full), ("Staged", staged), ("Deposit only", deposit),
                          ("Full minus staged", full - staged)]:
        print(f"{label}: USD {float(result):.2f}")
