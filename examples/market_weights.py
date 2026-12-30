"""A fictional two-market sensitivity check. Run with Python 3.9+."""
from fractions import Fraction


def scores(growth_weight):
    """Return weighted scores for fictional markets A and B."""
    w = Fraction(growth_weight)
    if not 0 <= w <= 1:
        raise ValueError("Growth weight must be between 0 and 1.")
    return 80 * w + 35 * (1 - w), 55 * w + 75 * (1 - w)


if __name__ == "__main__":
    crossover = Fraction(40, 65)
    assert scores(crossover)[0] == scores(crossover)[1]
    for percentage in (55, 60, 65):
        a, b = scores(Fraction(percentage, 100))
        leader = "Tie" if a == b else "A" if a > b else "B"
        print(f"{percentage}% growth weight | A {float(a):.2f} | B {float(b):.2f} | {leader}")
    print(f"Ranking switches at {float(crossover * 100):.2f}% growth weight.")
