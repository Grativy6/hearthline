"""Count the six actual prime signatures and compare reports at total 30."""

from collections import Counter
from itertools import accumulate
from math import comb
from pathlib import Path
import json
import sys

from check_rational_prime_populations import (
    admissible_for_all_assignments,
    lane_data,
    primes_to,
    primeside,
)


OFFSETS = (0, 36, 24, 6, 10, 1)
ODD_LANES = (0, 0, 6, 6, 1, 1)
ROWS = ((-1, -1, -1), (-1, -1, 1), (-1, -1, 0), (1, -1, 0), (0, -1, 0), (0, 1, 0))


def populations(total, bins):
    if bins == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in populations(total - first, bins - 1):
            yield (first, *rest)


def recover(total, signs, first_occupied, third_occupied):
    x, y, z = signs
    # Division is exact for reports of actual populations.
    a, ar = divmod(third_occupied - z, 2)
    b, br = divmod(third_occupied + z, 2)
    c, cr = divmod(first_occupied + x, 2)
    d, dr = divmod(total + y, 2)
    assert ar == br == cr == dr == 0
    e = first_occupied - c - third_occupied
    f = total - first_occupied - d
    return (a, b, e, c, f, d)


def normal_form(word):
    a, b, e, c, f, d = word
    u, f = divmod(f, 2)
    t, e = divmod(e + u, 2)
    return (a + t, b + t, e, c + u, f, d)


def choices(canonical):
    a, b, e, c, f, d = canonical
    return {
        (a - i, b - i, e + 2 * i - j, c - j, f + 2 * j, d)
        for i in range(min(a, b) + 1)
        for j in range(min(c, e + 2 * i) + 1)
    }


def main():
    level, bound, modulus, _, macros, places = lane_data(OFFSETS, ODD_LANES, ROWS)
    size = len(macros)
    readings = {(i, c): tuple(primeside(z, j) for j in range(3)) for i, c, z in places}
    steps = {p: admissible_for_all_assignments(places, p, modulus, bound) for p in primes_to(101)}
    # Bin c occupies consecutive macro indices in this witness. Each prefix sums the
    # signed or unsigned answers obtained directly from the actual modular addresses.
    def prefix(c, sensor):
        a = (readings[i, c] for i in range(size))
        return tuple(accumulate((sensor(row) for row in a), initial=0))

    sensors = (
        lambda r: r[0], lambda r: r[1], lambda r: r[2],
        lambda r: abs(r[0]), lambda r: abs(r[2]),
    )
    prefixes = [[prefix(c, sensor) for c in range(6)] for sensor in sensors]
    groups = Counter()
    expanded = {}
    edge, interior = set(), set()
    for word in populations(size, 6):
        cuts = tuple(accumulate(word, initial=0))
        result = tuple(sum(p[c][cuts[c+1]] - p[c][cuts[c]] for c in range(6)) for p in prefixes)
        signed = result[:3]
        assert recover(size, signed, *result[3:]) == word
        canonical = normal_form(word)
        assert expanded.setdefault(signed, canonical) == canonical
        groups[signed] += 1
        if signed == (-30, -30, 0):
            edge.add(word)
        if signed == (-1, -4, 3):
            interior.add(word)
    assert sum(groups.values()) == comb(35, 5)
    # Independent check: compare direct counts against the size of the two move ranges.
    for signed, multiplicity in groups.items():
        a, b, e, c, _, _ = expanded[signed]
        assert multiplicity == sum(1 + min(c, e + 2*i) for i in range(min(a, b) + 1))
    assert edge == choices((15, 15, 0, 0, 0, 0))
    assert interior == choices((3, 6, 0, 8, 0, 13))
    assert len(edge) == len(interior) == 16
    # Losing either occupied total identifies distinct real assignments of the same size.
    def read(word):
        signs = tuple(sum(n*r[j] for n, r in zip(word, ROWS, strict=True)) for j in range(3))
        return signs, sum(word[:4]), word[0] + word[1]
    a, b = read((1,1,0,0,0,0)), read((0,0,2,0,0,0))
    assert a[:2] == b[:2] and a[2] != b[2]
    a, b = read((0,0,1,1,0,0)), read((0,0,0,0,2,0))
    assert a[0] == b[0] and a[2] == b[2] and a[1] != b[1]
    return {
        "level": level, "macro_indices": size, "candidate_places": len(places),
        "compatible_address_assignments": 6**size, "tested_primes": len(steps),
        "largest_prime": max(steps), "tested_step_range": [1, bound-1],
        "compatible_single_steps": sum(steps.values()), "histograms_at_30": sum(groups.values()),
        "signed_reports_at_30": len(groups), "largest_report_fiber_at_30": max(groups.values()),
        "edge_histograms": len(edge), "interior_histograms": len(interior),
        "edge_occupied_third": sorted({w[0]+w[1] for w in edge}),
        "interior_row_lengths": [1,3,5,7],
    }


if __name__ == "__main__":
    output = json.dumps(main(), indent=2) + "\n"
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(output, encoding="utf8")
    print(output, end="")
