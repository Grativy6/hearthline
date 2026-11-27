"""Exact checks for the finite positive-part collision charge and the scalar ceiling."""

from fractions import Fraction
from pathlib import Path
import json
import sys


def ceil_nonnegative(x):
    return max(0, -(-x.numerator // x.denominator))


def ceil_log(base, cutoff):
    """First nonnegative exponent whose power reaches the integer cutoff."""
    n, value = 0, 1
    while value < cutoff:
        n += 1
        value *= base
    return n


def direct_charge(p, order, cutoff, weight):
    """Visit each integer exponent separately, including the first powers outside the cutoff."""
    a = weight * cutoff
    active = []
    total = Fraction(0)
    power = 1
    e = 0
    while True:
        if e % 2 == 1 and e % order == 0:
            deficit = max(Fraction(a, power) - weight, 0)
            if deficit:
                active.append(e)
                total += deficit
        if power > cutoff * p:
            break
        power *= p
        e += 1
    return active, total


def check():
    cases = 0
    budget_cases = 0
    endpoints = {}
    for p in (2, 3, 5, 7, 17, 479):
        for order in (1, 3, 5, 15):
            q = p**order
            cutoffs = set(range(1, 33))
            for odd_power in (1, 3, 5, 7):
                cutoffs.update(q**odd_power + offset for offset in (-1, 0, 1))
            for cutoff in sorted(cutoffs):
                k = ceil_log(q, cutoff) // 2
                for weight in (1, 2, 7):
                    a = cutoff * weight
                    active, finite = direct_charge(p, order, cutoff, weight)
                    assert active == [order * (2*j + 1) for j in range(k)]
                    raw = Fraction(a * q, q*q - 1)
                    tail = raw * Fraction(1, q*q)**k
                    assert raw - finite == tail + k * weight
                    assert finite == raw * (1 - Fraction(1, q*q)**k) - k * weight
                    for places, lifts in ((1, 1), (6, 17)):
                        for loss in (Fraction(0), lifts * places * finite, lifts * places * finite / 2):
                            old = ceil_nonnegative(lifts * places * raw - loss)
                            new = ceil_nonnegative(lifts * places * finite - loss)
                            assert new + lifts * places * k * weight <= old
                            budget_cases += 1
                    cases += 1
                    if p == 2 and order == 1 and cutoff in (7, 8, 9) and weight == 1:
                        endpoints[cutoff] = {"exponents": active, "finite": str(finite), "raw": str(raw)}

    # If the positive-excess hypothesis is dropped, truncating both ceilings at zero can
    # erase an integer difference. The geometry and the arithmetic still have an exact gap.
    p, order, cutoff, weight = 2, 1, 8, 1
    active, finite = direct_charge(p, order, cutoff, weight)
    raw = Fraction(cutoff * p, p*p - 1)
    loss = 10
    assert active == [1] and raw > finite and ceil_nonnegative(raw-loss) == ceil_nonnegative(finite-loss) == 0
    assert endpoints == {
        7: {"exponents": [1], "finite": "5/2", "raw": "14/3"},
        8: {"exponents": [1], "finite": "3", "raw": "16/3"},
        9: {"exponents": [1, 3], "finite": "29/8", "raw": "6"},
    }
    return {"finite_sums": cases, "ceiling_comparisons": budget_cases, "cutoffs_around_equality": endpoints,
            "saturation_example": {"raw": str(raw), "finite": str(finite), "loss": loss, "both_cutoffs": 0}}


if __name__ == "__main__":
    result = json.dumps(check(), indent=2) + "\n"
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(result, encoding="utf-8")
    print(result, end="")
