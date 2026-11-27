"""Exact finite examples for the marked-place count, order of products, and factorial bound."""

from fractions import Fraction
from itertools import product
from math import ceil, factorial
import json


def marked_places():
    cases = 0
    tight_half = 0
    # sizes gives the number of a-places on either side of each conjugate pair.
    for sizes in product((1, 2, 3), repeat=3):
        total = 2 * sum(sizes)
        for choices in product((-1, 0, 1), repeat=3):
            marked = [size for size, side in zip(sizes, choices) if side]
            count = sum(marked)
            assert len(marked) <= count and 2 * count <= total
            tight_half += 2 * count == total
            for lifts, prime in [(2, 17), (5, 3), (7, 13)]:
                scale = 11
                all_places = 4 * total
                exponent = ceil(Fraction(2 * lifts * all_places * scale, prime))
                price = Fraction(12 * scale * count, prime)
                price += Fraction(len(marked) * exponent, lifts * all_places)
                assert price <= Fraction(7 * scale * total, prime) + Fraction(1, lifts)
            cases += 1
    return {"markings": cases, "full_half_cases": tight_half}


def factorials(limit):
    primes = []
    terms = 0
    for cutoff in range(1, limit + 1):
        if cutoff >= 2 and all(cutoff % p for p in primes if p * p <= cutoff):
            primes.append(cutoff)
        divisor = 1
        for p in primes:
            quotient = cutoff // p
            assert cutoff <= 2 * quotient * p
            divisor *= p**quotient
            terms += 1
        value = factorial(cutoff)
        assert value % divisor == 0 and value <= cutoff**cutoff
    return {"positive_cutoffs": limit, "prime_cutoff_pairs": terms}


def apply_matrix(matrix, vector, modulus):
    a, b, c, d = matrix
    x, y = vector
    return (a * x + b * y) % modulus, (c * x + d * y) % modulus


def compose(left, right, modulus):
    a, b, c, d = left
    e, f, g, h = right
    entries = (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
    return tuple(entry % modulus for entry in entries)


def all_products(modulus):
    vectors = list(product(range(modulus), repeat=2))
    matrices = list(product(range(modulus), repeat=4))
    images = {matrix: {apply_matrix(matrix, v, modulus) for v in vectors} for matrix in matrices}
    kernels = {matrix: {v for v in vectors if apply_matrix(matrix, v, modulus) == (0, 0)}
               for matrix in matrices}
    indices = {matrix: len(vectors) // len(images[matrix]) for matrix in matrices}
    strict = 0
    for left in matrices:
        for right in matrices:
            actual = indices[compose(left, right, modulus)]
            assert actual == indices[right] * len(kernels[left] & images[right])
            assert actual <= indices[left] * indices[right]
            strict += actual < indices[left] * indices[right]
    return {"modulus": modulus, "ordered_pairs": len(matrices)**2, "strict_upper_bound": strict}


def index_at_seventeen(matrix):
    vectors = product(range(17), repeat=2)
    return 289 // len({apply_matrix(matrix, v, 17) for v in vectors})


if __name__ == "__main__":
    left = (1, 0, 0, 0)
    right = (0, 1, 0, 0)
    ordered = [index_at_seventeen(matrix) for matrix in
               (left, right, compose(left, right, 17), compose(right, left, 17))]
    assert ordered == [17, 17, 17, 289]

    # Dropping the ceiling term can fail for the numerical model.
    example = Fraction(12, 17) + Fraction(1, 4)
    assert Fraction(14, 17) < example <= Fraction(14, 17) + Fraction(1, 2)
    print(json.dumps({
        "products": [all_products(n) for n in (2, 3, 4)],
        "indices_at_17": ordered,
        "pairing": marked_places(),
        "factorial": factorials(289),
        "rounding_price": str(example),
        "price_without_rounding": str(Fraction(14, 17)),
    }, indent=2))
