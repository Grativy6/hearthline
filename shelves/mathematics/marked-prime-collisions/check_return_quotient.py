"""Check the arithmetic labels of marked pairs, independently of the number-field representation."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import json
import sys


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def order_at_base(p, base):
    assert gcd(p, base) == 1
    residue, order = -p % base, 1
    while residue != 1:
        residue = -p * residue % base
        order += 1
    return order


def tower_factor(level):
    power, exponent = 1, 5
    while 3 * power <= level:
        power *= 3
        exponent += 1
    return 2**level * 3**exponent


def orbit_check(p, base, level):
    tower = tower_factor(level)
    modulus = base * tower
    order = order_at_base(p, base)
    assert order % 2 == 1
    remainder, leftover = divmod(p**order + 1, base)
    assert leftover == 0
    # The bounded residue computes the same pair count without forming p**order.
    compact, leftover = divmod((pow(p, order, modulus) + 1) % modulus, base)
    assert leftover == 0 and compact == remainder % tower
    groups = gcd(tower, compact)
    shift = pow(-p, order, modulus)
    places = {1 + base*i for i in range(tower)}
    assert all(gcd(z, modulus) == 1 for z in places)
    pending = places.copy()
    sizes = Counter()
    labels = set()
    while pending:
        first = min(pending)
        z = first
        orbit = []
        while True:
            orbit.append(z)
            z = z * shift % modulus
            if z == first:
                break
        assert pending.issuperset(orbit)
        pending.difference_update(orbit)
        label = first % (base*groups)
        # Compare every actual orbit with all residue lifts having the proposed label.
        assert set(orbit) == set(range(label, modulus, base*groups))
        assert label not in labels
        labels.add(label)
        sizes[len(orbit)] += 1
    assert sizes == {tower // groups: groups}
    assert labels == {1 + base*j for j in range(groups)}
    return {"p":p, "tower_level":level, "distinguished_places":tower, "local_order":order,
            "carry_mod_tower":compact, "pair_count":groups, "places_per_pair":tower//groups,
            "pair_modulus":base*groups}


def direct_order_tests():
    checks = 0
    for base in (12, 24, 36, 48, 240, 18480, 36960, 55440):
        for s in range(7):
            for h in range(5):
                tower = 2**s * 3**h
                for carry in range(-15, 16):
                    period = tower // gcd(tower, carry)
                    u = 1 + base*carry
                    assert pow(u, period, base*tower) == 1
                    for prime in (2, 3):
                        if period % prime == 0:
                            assert pow(u, period//prime, base*tower) != 1
                    checks += 1
    # Limited base divisibility changes the multiplicative period.
    assert pow(3, 2, 8) == 1 and pow(3, 1, 8) != 1
    assert pow(5, 3, 12) != 1
    return checks


def check_divisor_factor():
    checked = 0
    for lifts in (4, 8, 16, 128, 16384):
        for p in (2, 3, 5, 17, 479):
            r, power = 0, 1
            while power < lifts:
                r += 1
                power *= p
            for f in (1, 2, 3, 5):
                q = p**f
                k = lifts * (lifts+1) * r*r
                factor = Fraction(1, q**(2*r)) + Fraction(r*r, k*q)
                assert factor <= Fraction(1, lifts*q)
                checked += 1
    assert Fraction(1, 2**2) + Fraction(1, 6*2) > Fraction(1, 2*2)
    return checked


if __name__ == "__main__":
    base, d = 18480, 9239
    primes = (479, 34319, 35279, 535919, 665279)
    assert is_prime(d) and all(is_prime(p) for p in primes)
    squares = {j*j % d for j in range(d)}
    assert all(p % d not in squares and pow(p, (d-1)//2, d) == d-1 for p in primes)
    assert 535919 % base == 665279 % base == base-1
    assert (535919+1)//base == 29 and (665279+1)//base == 36
    assert order_at_base(239, base) == 10 and 239 % d not in squares
    assert pow(-239, 10, base) == 1 and -pow(239, 10, base) % base == base-1
    tables = [orbit_check(p, base, level) for level in (1, 2, 3, 4, 5) for p in primes]
    at_three = {row["p"]:row["pair_count"] for row in tables if row["tower_level"] == 3}
    assert at_three == {479:6, 34319:3, 35279:3, 535919:1, 665279:36}
    result = {"principal_unit_tests":direct_order_tests(), "divisor_factor_tests":check_divisor_factor(),
              "orbit_tables":tables, "even_order_control":{"p":239,"order":10}}
    text = json.dumps(result, indent=2) + "\n"
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(text, encoding="utf-8")
    print(text, end="")
