"""Exact finite examples for the fifth-power argument. Run with Python's standard library."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def legendre(n, d):
    symbol = pow(n % d, (d - 1) // 2, d)
    assert symbol in (0, 1, d - 1)
    return -1 if symbol == d - 1 else symbol


def finite_prime_weights(top):
    """The base p is a formal log(p) coefficient. No floating point is used."""
    bases = [0] * (top + 1)
    composite = bytearray(top + 1)
    for p in range(2, top + 1):
        if composite[p]:
            continue
        if p * p <= top:
            composite[p*p:top+1:p] = bytes([1]) * ((top - p * p) // p + 1)
        power = p
        while power <= top:
            assert bases[power] == 0
            bases[power] = p
            power *= p
    return bases


def mod8_ledger(n, d):
    """Four real Dirichlet characters on 1, 3, 5, 7 modulo 8."""
    if n % 2 == 0:
        return (0, 0)
    a, b = {1: (0, 0), 3: (1, 0), 5: (0, 1), 7: (1, 1)}[n % 8]
    characters = [(-1) ** (i*a + j*b) for i, j in product(range(2), repeat=2)]
    return sum(characters), sum(chi * legendre(n, d) for chi in characters)


def small_counts():
    top = 10**5
    bases = finite_prime_weights(top)
    checked = 0
    marks = {}
    ds = [7, 23, 47, 239, 479]
    assert all(prime(d) and d % 8 == 7 for d in ds)
    for d in ds:
        direct = Counter()
        by_characters = Counter()
        for n in range(1, top + 1):
            p = bases[n]
            if p:
                a, b = mod8_ledger(n, d)
                digit = (1 - legendre(n, d)) if n % 8 == 1 else 0
                assert a - b == 4*digit
                direct[p] += digit
                by_characters[p] += (a - b) // 4
                checked += 1
                if d == 7 and n in (17, 25, 49):
                    marks[str(n)] = {"base": p, "untwisted_sum": a, "twisted_sum": b, "weight_in_log_base": digit}
        assert direct == by_characters
    return {"limit": top, "auxiliary_primes": ds, "prime_power_checks": checked, "mod8_examples": marks}


def cyclic_log(n, p, gen):
    x = 1
    for i in range(p - 1):
        if n % p == x:
            return i
        x = x * gen % p
    raise ValueError("nonunit or incorrect generator")


def large_ledger(n):
    """All 3,840 characters modulo 18,480 in the 60th cyclotomic ring."""
    q = 18480
    if gcd(n, q) != 1:
        return 0
    a, b = next((i, j) for i in range(2) for j in range(4)
                if (-1)**i * 3**j % 16 == n % 16)
    indices = [a, b] + [cyclic_log(n, p, g) for p, g in [(3, 2), (5, 2), (7, 3), (11, 2)]]
    orders = [2, 4, 2, 4, 6, 10]
    polynomial = [0] * 60
    for character in product(*(range(k) for k in orders)):
        exponent = sum((60//k)*i*j for k, i, j in zip(orders, indices, character))
        polynomial[exponent % 60] += 1
    # Φ60 = X^16 + X^14 - X^10 - X^8 - X^6 + X^2 + 1.
    for j in range(59, 15, -1):
        c = polynomial[j]
        for i, coef in [(16, 1), (14, 1), (10, -1), (8, -1), (6, -1), (2, 1), (0, 1)]:
            polynomial[j - 16 + i] -= c * coef
    assert polynomial[1:] == [0] * 59
    return polynomial[0]


def proof_modulus():
    d = 1764839
    assert prime(d) and d % 314160 == 194039
    qs = [18481, 55441, 92401, 110881, 129361]
    assert all(prime(p) for p in qs)
    ns = sorted(set(range(1, 34)) | set(qs) | {d, d*d, qs[0]**2})
    examples = {}
    for n in ns:
        count = large_ledger(n)
        assert count == (3840 if n % 18480 == 1 else 0)
        twisted = legendre(n, d) * count
        digit = (1-legendre(n, d)) if n % 18480 == 1 else 0
        assert count - twisted == 3840*digit
        if n in qs or n == d*d:
            examples[str(n)] = digit
    return {"modulus": 18480, "totient": 3840, "auxiliary_prime": d, "tested_inputs": len(ns),
            "prime_power_digits": examples}


def exponents():
    one = Fraction(1)
    sigma = Fraction(2, 3)
    gate = Fraction(7, 10)
    coarse = 1 - Fraction(2, 5)
    assert coarse < sigma < gate
    assert gate - sigma == Fraction(1, 30)
    assert gate - Fraction(6, 5) == -one / 2
    assert 2 - Fraction(4, 3) == sigma and Fraction(7, 5) - Fraction(4, 3) == Fraction(1, 15)
    return {"coarse_zero_line": str(coarse), "inner_contour": str(sigma), "count_exponent": str(gate),
            "room_for_log_squared": str(gate-sigma), "fifth_gap_factor": "-6/5",
            "final_power": "-1/2", "integer_fifth_cutoffs_through_100000": 10}


if __name__ == "__main__":
    print(json.dumps({"small": small_counts(), "proof_modulus": proof_modulus(), "exponents": exponents()},
                     indent=2))
