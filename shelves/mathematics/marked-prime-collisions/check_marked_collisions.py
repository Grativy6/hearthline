"""Exact arithmetic for the first collision and the price of uncovering one pair."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import json
import sys


BASE = 18_480
DISCRIMINANT_PRIME = 9_239
PRIME = 479


def is_prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def powers_of_unit(value, modulus):
    """List the distinct powers from the identity until it returns."""
    assert gcd(value, modulus) == 1
    current = 1
    result = []
    while True:
        result.append(current)
        current = current * value % modulus
        if current == 1:
            return result


def check_residues():
    units = [r for r in range(BASE) if gcd(r, BASE) == 1]
    selected = [r for r in units if pow(-r, 15, BASE) == 1]
    by_factors = [
        r for r in units
        if r % 240 == 239 and pow(-r, 3, 7) == 1 and pow(-r, 5, 11) == 1
    ]
    assert selected == by_factors
    assert len(units) == 3840 and len(selected) == 15 and min(selected) == PRIME
    orders = Counter(len(powers_of_unit(-r, BASE)) for r in selected)
    assert orders == {1: 1, 3: 2, 5: 4, 15: 8}
    assert is_prime(PRIME) and is_prime(DISCRIMINANT_PRIME)
    assert DISCRIMINANT_PRIME == BASE // 2 - 1
    assert len(powers_of_unit(-PRIME, BASE)) == 15
    squares = {k * k % DISCRIMINANT_PRIME for k in range(DISCRIMINANT_PRIME)}
    assert PRIME not in squares
    assert pow(PRIME, (DISCRIMINANT_PRIME - 1) // 2, DISCRIMINANT_PRIME) == DISCRIMINANT_PRIME - 1
    return {"unit_classes": len(units), "eligible_classes": selected, "order_counts": dict(orders)}


def check_tower():
    # At tower exponent 3 the defining factor is 3^(floor(log_3 3)+5) * 2^3.
    degree = 3**6 * 2**3
    modulus = BASE * degree
    places = {1 + BASE * k for k in range(degree)}
    assert all(gcd(x, modulus) == 1 for x in places)
    local_order = len(powers_of_unit(-PRIME, BASE))
    full_powers = powers_of_unit(-PRIME, modulus)
    orbit_size, rem = divmod(len(full_powers), local_order)
    assert rem == 0 and orbit_size % 2 == 0

    # Enumerate cosets in the full unit group, then intersect each with the actual a-places.
    # An even power fixes the induced prime. An odd power takes it to its conjugate.
    labels = {}
    fibers = []
    unseen = places.copy()
    while unseen:
        start = min(unseen)
        orbit = {}
        for exponent, power in enumerate(full_powers):
            place = start * power % modulus
            if place in places:
                orbit[place] = exponent % 2
        assert len(orbit) == orbit_size
        assert Counter(orbit.values()) == {0: orbit_size // 2, 1: orbit_size // 2}
        assert unseen.issuperset(orbit)
        for place, side in orbit.items():
            labels[place] = (len(fibers), side)
        fibers.append(len(orbit))
        unseen.difference_update(orbit)

    full_mark = {(i, i % 2) for i in range(len(fibers))}
    one_erased = full_mark - {(0, 0)}
    marks = {"empty": set(), "full": full_mark, "one_erased": one_erased,
             "alternate_pairs": {mark for mark in full_mark if mark[0] % 2 == 0}}
    terms = {}
    tail_base = PRIME**local_order
    one_tail = Fraction(tail_base, tail_base**2 - 1)
    retained = 4
    max_exp = 2 * retained * local_order
    for name, selected in marks.items():
        selected_places = sum(label in selected for label in labels.values())
        uncovered = degree - 2 * selected_places
        assert uncovered == degree - len(selected) * orbit_size
        finite_mass = Fraction(0)
        counts = {}
        for e in range(1, max_exp + 1, 2):
            shift = pow(-PRIME, e, modulus)
            hits = 0
            for x in places:
                y = shift * x % modulus
                if y in places and labels[x] not in selected and labels[y] not in selected:
                    hits += 1
            if hits:
                counts[e] = hits
                finite_mass += Fraction(hits, PRIME**e)
        expected = {local_order * (2*j + 1): uncovered for j in range(retained)} if uncovered else {}
        assert counts == expected
        # Infinite tail after four retained terms, in units of the row length a.
        assert finite_mass + uncovered * one_tail / tail_base**(2 * retained) == uncovered * one_tail
        terms[name] = {"marked_pairs": len(selected), "uncovered_places": uncovered,
                       "nonzero_term_counts": counts}
    assert terms["one_erased"]["uncovered_places"] == orbit_size
    return {"tower_exponent": 3, "a_places": degree, "q1": modulus, "local_order": local_order,
            "global_order": len(full_powers), "places_per_pair": orbit_size,
            "number_of_pairs": len(fibers), "marks": terms}


def check_positive_levels():
    # For a proposed order t, testing t and t divided by each prime factor proves minimality.
    levels = [*range(1, 65), 308]
    for level in levels:
        power = 1
        h = 5
        while 3 * power <= level:
            power *= 3
            h += 1
        degree = 2**level * 3**h
        modulus = BASE * degree
        order = 5 * 2**(level - 1) * 3**h
        assert pow(-PRIME, order, modulus) == 1
        for factor in (2, 3, 5):
            if order % factor == 0:
                assert pow(-PRIME, order // factor, modulus) != 1
        assert 6 * (order // 15) == degree
    return {"consecutive_levels": [1, 64], "additional_level": 308, "levels_tested": len(levels)}


if __name__ == "__main__":
    report = {"residues": check_residues(), "tower": check_tower(), "positive_levels": check_positive_levels()}
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(text, encoding="utf-8")
    print(text, end="")
