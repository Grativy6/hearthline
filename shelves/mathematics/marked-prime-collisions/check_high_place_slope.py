"""Enumerate Frobenius fibers and compute the local norm from their individual weights."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys


BASE = 18480
P = 479
READ_MODULUS = 12*BASE


def tower(s):
    l0 = 81
    power = 1
    while 3*power <= s:
        l0 *= 3
        power *= 3
    return 3*l0*2**s


def find_fibers(level):
    t = tower(level)
    modulus = BASE*t
    order, x = 1, -P % BASE
    while x != 1:
        x = -P*x % BASE
        order += 1
    assert order == 15
    g = -P % modulus
    fibers = {}
    for sign in (1,-1):
        distinguished = {sign*(1+BASE*i) % modulus for i in range(t)}
        pending = distinguished.copy()
        while pending:
            start = min(pending)
            sides = [[],[]]
            z, n = start, 0
            while True:
                sides[n%2].append(z)
                n += 1
                z = z*g % modulus
                if z == start:
                    break
            assert n%2 == 0
            landed = set(sides[0]+sides[1]) & distinguished
            assert landed <= pending
            pending -= landed
            orbit_key = (sign,start)
            for side, points in enumerate(sides):
                frozen = frozenset(points)
                assert len(frozen) == n//2
                fibers[(orbit_key,side)] = frozen
    assert len(fibers)==24
    assert sum(map(len,fibers.values()))==2*order*t
    assert len(frozenset().union(*fibers.values())) == 2*order*t
    return modulus, fibers


def all_subsets(observations):
    for n in range(len(observations)+1):
        for pattern in combinations(observations,n):
            yield set(pattern)


def check_level(level):
    modulus, fibers = find_fibers(level)
    assert modulus%READ_MODULUS == 0
    by_point = {point:key for key,points in fibers.items() for point in points}
    opposite = lambda key: (key[0],1-key[1])
    negative = (-1) % modulus
    anchor = by_point[negative]
    assert by_point[-110881 % modulus] == opposite(anchor)
    high_origins = [negative, -1-BASE, -1-2*BASE]
    sample = [h*pow(-P,step,modulus)%modulus for h in high_origins for step in (0,15)]
    assert len(set(sample)) == 6
    off, high = 3, 7
    masks, odd_results = 0, 0
    even_balanced, even_unbalanced, nonzero_cancels = False, False, False
    for chosen in all_subsets(sample):
        masks+=1
        high_counts=Counter(by_point[z] for z in chosen)
        nonunit = set()
        for key,points in fibers.items():
            partner = opposite(key)
            expected = (high_counts[partner]-high_counts[key])*(high-off)
            if expected:
                nonunit.add(key)
            elif high_counts[key]:
                nonzero_cancels=True
            # Recount individual places from scratch, with two different lift increments.
            for shift in (0,11):
                side_weight = lambda side: sum((high if z in chosen else off)+shift for z in side)
                assert side_weight(fibers[partner])-side_weight(points)==expected
            if key[0][0]==1:
                assert expected==0
        if len(chosen)%2:
            assert nonunit
            assert any((high_counts[k]-high_counts[opposite(k)])%2 for k in nonunit)
            odd_results+=1
        elif nonunit:
            even_unbalanced=True
        else:
            even_balanced=True
    assert even_balanced and even_unbalanced and nonzero_cancels

    # Start with a sample meeting all twelve residue classes above -1 mod BASE.
    raw = {-1-BASE*i+modulus for i in range(57)}
    groups = defaultdict(list)
    for z in raw:
        groups[z%READ_MODULUS].append(z)
    assert len(groups)==12
    largest = max(groups.values(),key=len)
    assert 12*len(largest)>=len(raw)
    pivot = largest[0]
    ratios = sorted(a*pow(b,-1,modulus)%modulus for a in largest for b in largest)
    moved=0
    for i in range(12):
        target=(-1+BASE*i)%modulus
        move=target*pow(pivot,-1,modulus)%modulus
        assert move%BASE==1
        shifted={z*move%modulus for z in largest}
        assert len(shifted)==len(largest)
        assert {z%READ_MODULUS for z in shifted}=={target%READ_MODULUS}
        assert {by_point[z] for z in shifted}=={by_point[target]}
        assert sorted(a*pow(b,-1,modulus)%modulus for a in shifted for b in shifted)==ratios
        moved+=1
    # Read three nonempty, centered high places on the original board, before any reduction.
    centered={(-1-i*READ_MODULUS)%modulus for i in range(3)}
    assert len(centered)==3 and {by_point[z] for z in centered}=={anchor}
    shift=5
    norm=Fraction(1)
    # Each factor is the unmarked denominator or numerator in the local product.
    # Pair consecutive Frobenius positions to avoid creating huge intermediate integers.
    for z in fibers[anchor]:
        partner=z*(-P)%modulus
        assert by_point[partner]==opposite(anchor)
        source_weight=(high if z in centered else off)+shift
        target_weight=(high if partner in centered else off)+shift
        norm*=Fraction(P**target_weight,P**source_weight)
    assert norm==Fraction(1,P**(3*(high-off)))
    return dict(level=level,modulus=modulus,places_walked=sum(map(len,fibers.values())),
                subsets=masks,odd_subsets_with_unmatched_parity=odd_results,
                destinations_tested=moved,centered_places=len(centered),
                negative_side=str(norm),positive_side=str(1/norm))


def run():
    levels=[check_level(s) for s in (2,3)]
    assert tower(1)%12!=0
    return dict(p=P,base=BASE,refined_modulus=READ_MODULUS,
                negative_reading=READ_MODULUS-1,
                first_return_reading=(-pow(-P,15,READ_MODULUS))%READ_MODULUS,
                levels=levels,odd_period_boundary=tower(1)//gcd(tower(1),(P**15+1)//BASE))


if __name__=="__main__":
    payload=json.dumps(run(),indent=2)+"\n"
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(payload,encoding="utf-8")
    print(payload,end="")
