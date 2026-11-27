"""Walk Frobenius orbits and compare them with the proposed finite-prime residue tables."""

from fractions import Fraction as Q
from math import ceil, gcd
from pathlib import Path
import json
import sys


BASE = 18480
PRIMES = (479, 34319, 35279, 535919, 665279)


def local_order(p):
    x, order = -p % BASE, 1
    while x != 1:
        x = -p*x % BASE
        order += 1
    return order


def tower(level):
    # The extra power of three changes when the level crosses a power of three.
    power, exponent = 1, 5
    while 3*power <= level:
        power *= 3
        exponent += 1
    return 2**level * 3**exponent


def check_places(p, level):
    t = tower(level)
    modulus = BASE*t
    o = local_order(p)
    assert o % 2 == 1 and gcd(p, modulus) == 1
    b, leftover = divmod(p**o + 1, BASE)
    assert leftover == 0
    groups = gcd(t, b)
    period = t//groups
    refined = 2*BASE*groups
    row = dict(p=p, level=level, order=o, pairs=groups, period=period)
    if period % 2:
        assert modulus % refined != 0
        return dict(row, oriented=False)

    assert modulus % refined == 0
    table = [set(), set()]
    places = 0
    for i in range(groups):
        start = 1 + BASE*i
        walk = [set(), set()]
        point, step = start, 0
        # The reference is a direct walk in the original, larger ring.
        while True:
            assert point not in walk[step % 2]
            walk[step % 2].add(point)
            point = -p*point % modulus
            step += 1
            if point == start:
                break
        assert step == o*period and walk[0].isdisjoint(walk[1])
        for side in (0, 1):
            labels = {start*pow(-p, 2*k+side, refined) % refined for k in range(o)}
            assert len(labels) == o and table[side].isdisjoint(labels)
            table[side].update(labels)
            # Explicitly include EVERY lift of a listed residue in the tower.
            predicted = {z for label in labels for z in range(label, modulus, refined)}
            assert predicted == walk[side]
            places += len(predicted)
        conjugate = (start + BASE*groups) % modulus
        assert conjugate in walk[1] and conjugate not in walk[0]
    assert table[0].isdisjoint(table[1]) and places == t*o
    return dict(row, oriented=True, table_classes_per_side=groups*o, individual_places_checked=places)


def check_bounds():
    total = 0
    for groups in (1, 3, 6, 36):
        for k in range(groups+1):
            share = Q(k, groups)
            for collision, loss in ((Q(1,3), Q(1)), (Q(5,4), Q(5,4)), (Q(13,3), Q(1))):
                # collision is m*C_empty in these normalized arithmetic controls.
                target = 2*loss
                raw = collision+loss
                marked = (1-share)*collision + (1+share)*loss
                assert marked == (1-share)*raw + share*target
                assert (marked <= target) == (k == groups or collision <= loss)
                j = max(0, ceil(share*(collision-loss)))
                assert raw-j <= marked
                if j:
                    assert raw-(j-1) > marked
                total += 1
    return total


def main():
    rows = [check_places(p, level) for level in range(1, 6) for p in PRIMES]
    assert sum(r["oriented"] for r in rows) == 22
    r = 110880
    assert (1+r) % r == 1 and (1+r) % (2*r) != 1
    assert pow(-479, 2, 2*r) != 1 and pow(-479, 30, 2*r) == 1
    other = 1 + 4*BASE
    assert other % r != 1 and pow(other, 15, 2*r) == 1
    out = dict(tables=rows, oriented_tables=22, odd_period_controls=3,
               individual_places_checked=sum(row.get("individual_places_checked",0) for row in rows),
               exact_interpolation_controls=check_bounds(),
               at_479=dict(pair_modulus=r, refined_modulus=2*r, opposite_offset=1+r,
                           same_prime_two_step_phase=pow(-479,2,2*r),
                           different_pair_lost_by_fifteenth_power=other))
    return out


if __name__ == "__main__":
    result = json.dumps(main(), indent=2) + "\n"
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(result, encoding="utf-8")
    print(result, end="")
