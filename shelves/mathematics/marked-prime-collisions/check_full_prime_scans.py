"""Exact signed counts at all reference positions of the 72-slot local prime tests."""

from functools import reduce
from math import gcd, isqrt
from pathlib import Path
import json
import sys

from check_rational_prime_populations import BASE, admissible_for_all_assignments, lane_data, primes_to, primeside

PERIODS = {
    1: 535919, 2: 628319, 3: 942479, 4: 3622079, 6: 776159, 9: 1829519,
    12: 6431039, 18: 6320159, 36: 665279,
}
EXTRA = 38586239
FOUR = ((0,)*4, (36,)*4, (24,24,60,60), (6,6,42,42), (10,46,28,64), (1,)*4)
BASE_ODD_LANE = {0:0, 6:6, 1:1}


def is_prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def local_order(p, modulus):
    x = (-p) % modulus
    for e in range(1, modulus+1):
        if x == 1:
            return e
        x = x*(-p) % modulus
    raise AssertionError("base element is not a unit")


def reference(g, a, u):
    return int((u-a-g) % (2*g) == 0) - int((u-a) % (2*g) == 0)


def actual_sides(p, order, g, a):
    modulus = 2*g*BASE
    first = -(1+BASE*a) % modulus
    other = first*pow(-p, order, modulus) % modulus
    assert first != other
    return modulus, first, other


def read(z, sides):
    modulus, first, other = sides
    r = z % modulus
    return int(r == other) - int(r == first)


def rank_over_q(rows):
    pivots = {}
    for source in rows:
        row = list(source)
        for i in sorted(pivots):
            if row[i]:
                pivot = pivots[i]
                a, b = pivot[i], row[i]
                row = [a*x-b*y for x, y in zip(row, pivot, strict=True)]
                divisor = reduce(gcd, row, 0)
                if divisor > 1:
                    row = [x//divisor for x in row]
        first = next((j for j, value in enumerate(row) if value), None)
        if first is not None:
            pivots[first] = row
    return len(pivots)


def main():
    cols = {b: tuple(range(b,72,9)) for b in range(9)}
    # The three allowed odd lanes give all their 24 offset residues directly by CRT.
    offsets = sorted({u for b in BASE_ODD_LANE for u in cols[b]})
    lanes = tuple(BASE_ODD_LANE[u % 9] for u in offsets)
    rows = tuple(tuple(primeside(-(1+BASE*u), j) for j in range(3)) for u in offsets)
    s, l0, total, _, macro, places = lane_data(offsets, lanes, rows)
    assert len(places) == 720 and total % (144*BASE) == 0
    checked_steps = {p:admissible_for_all_assignments(places,p,total,l0) for p in primes_to(101)}
    examples = [(p,g) for g,p in PERIODS.items()] + [(479,6), (EXTRA,72)]
    sensors = {}
    orders = {}
    for p,g in examples:
        assert is_prime(p) and pow(p,4619,9239)==9238
        order = local_order(p, BASE)
        quotient, rem = divmod(p**order+1, BASE)
        assert rem == 0 and gcd(total//BASE,quotient)==g
        orders[p] = order
        sensors[p] = [actual_sides(p,order,g,a) for a in range(2*g)]
    assert orders[479]==15 and all(orders[p]==1 for p in PERIODS.values())
    assert set(PERIODS)=={d for d in range(1,73) if 72%(2*d)==0}
    lookup = {(e,offsets[c]):z for e,c,z in places}
    tests = 0
    for p,g in examples[:-1]:
        for e,c,z in places:
            for a,t in enumerate(sensors[p]):
                assert read(z,t)==reference(g,a,offsets[c])
                tests += 1
    orbit_examples = {}
    for p,g in [(479,6),(535919,1),(665279,36),(1829519,9),(6320159,18)]:
        out = []
        for a,sensor in enumerate(sensors[p]):
            values = [sum(read(lookup[j,u],sensor) for j,u in enumerate(row)) for row in FOUR]
            out.append([values[0]+values[1]-2*values[2], values[2]+values[3]-2*values[4]])
            for typ,row in enumerate(FOUR):
                transformed = sum(read(lookup[j,u]*(1+BASE*a) % total, sensors[p][0])
                                  for j,u in enumerate(row))
                arithmetic = sum(reference(g,0,a+u+BASE*a*u) for u in row)
                assert transformed == arithmetic
        orbit_examples[p] = out
    assert all(v==[0,0] for p in (479,535919,665279) for v in orbit_examples[p])
    assert orbit_examples[1829519][:2]==[[-8,0],[0,-8]]
    assert all(v[1]==0 for v in orbit_examples[6320159])
    # Counting only at the initial reference would miss the difference in an unsymmetrized word.
    old=lambda a: sum(reference(36,a,u) for u in [0,36])-2*reference(36,a,24)
    assert old(0)==0 and old(24)==2
    # Translate the same eight arithmetic addresses; this takes one uniform column to every other.
    raw = [lookup[j,9*j] for j in range(8)]
    large_readings = {}
    for b in range(9):
        translated = [z*(1+BASE*b) % total for z in raw]
        assert len(set(translated))==8
        for j,z in enumerate(translated):
            assert z % (72*BASE)==-(1+BASE*(b+9*j)) % (72*BASE)
        for p in [*PERIODS.values(),479]:
            assert all(sum(read(z,sensor) for z in translated)==0 for sensor in sensors[p])
        large_readings[b]=tuple(sum(read(z,sensor) for z in translated) for sensor in sensors[EXTRA])
        assert sum(abs(x) for x in large_readings[b])==16
    assert len(set(large_readings.values()))==9
    # Sum of the two finer counts is fixed, independent of how the extra digit splits them.
    for count in range(65):
        values = {2*y-count for y in range(count+1)}
        assert (0 in values) == (count%2==0)
        assert values == set(range(-count,count+1,2))
    # Check the group rounding separately, including the first even group count.
    rounded=0
    for word_length in range(1,65):
        for pool in range(word_length,513):
            groups=pool//word_length
            odd=2*((groups-1)//2)+1
            assert 0<odd<=groups and odd%2==1 and groups<=2*odd
            assert pool<=2*groups*word_length and 2*groups*word_length<=4*odd*word_length
            rounded+=1
    def scan_rows(gs):
        return [[reference(g,a,t) for t in range(72)] for g in gs for a in range(g)]
    three=rank_over_q(scan_rows((6,1,36)))
    sharp=rank_over_q(scan_rows((36,18,9)))
    all_rows=scan_rows(PERIODS)
    assert (three,sharp,rank_over_q(all_rows),rank_over_q(all_rows+[[1]*72]))==(43,63,63,64)
    assert all(sum(row[u] for u in col)==0 for row in all_rows for col in cols.values())
    return dict(level=s,base=BASE,macro_indices=len(macro),direct_addresses=len(places),modular_reference_checks=tests,
                sparseness_primes_through=101,step_range=[1,l0-1],compatible_single_steps=sum(checked_steps.values()),
                physical_half_periods=PERIODS,old_rank=three,three_stage_rank=sharp,all_period_rank=63,
                all_periods_with_total_rank=64,free_directions_at_fixed_total=8,
                fourth_prime_two_exchange_readings=orbit_examples[1829519][:2],
                noncentered_four_slot_control=old(24),silent_columns=9,
                outside_board_prime=EXTRA,finite_period_144_distinct_profiles=len(set(large_readings.values())),
                tested_finer_pair_occupancies=[0,64],tested_odd_roundings=rounded,even_counterexample=[1,1])


if __name__ == "__main__":
    output=json.dumps(main(),indent=2)+"\n"
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(output,encoding="utf8")
    print(output,end="")
