"""Test the three local probes by multiplying residues in the full tower ring."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys


BASE = 18480
PRIMES = (479, 535919, 665279)
PAIR_COUNTS = (6, 1, 36)
SEQUENCE = ((-1,-1,-1), (-1,-1,1), (-1,-1,0), (1,-1,0), (0,-1,0), (0,1,0))
CORNERS = [SEQUENCE[i] for i in (0, 1, 3, 5)]


def sign_at_offset(g, offset):
    if offset % (2*g) == 0:
        return -1
    return int(offset % g == 0)


def expected(offset):
    return tuple(sign_at_offset(g,offset) for g in PAIR_COUNTS)


def size_of_base_fiber(level):
    power, l0 = 1, 81
    while power*3 <= level:
        power *= 3
        l0 *= 3
    return 3*l0*2**level


def readings_from_walk(p, modulus):
    # Walk all places of the entire Frobenius orbit, including every non-base phase.
    z = (-1) % modulus
    start = z
    side = -1
    signs = {}
    while True:
        assert z not in signs
        signs[z] = side
        z = -p*z % modulus
        side = -side
        if z == start:
            break
    assert side == -1
    return signs


def barycentric(point):
    x,y,z = map(F,point)
    return ((1-y-2*x-4*z)/8, (1-y-2*x+4*z)/8, (1-y+2*x)/4, (1+y)/2)


def from_weights(counts, points):
    total = sum(counts)
    return tuple(sum(F(c)*point[j] for c,point in zip(counts,points,strict=True))/total for j in range(3))


def determinant(rows):
    (a,b,c),(d,e,f),(g,h,i)=rows
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def check_level(level):
    T = size_of_base_fiber(level)
    m = BASE*T
    assert T%72==0
    fibers = [readings_from_walk(p,m) for p in PRIMES]
    triples = []
    for i in range(T):
        address = -(1+BASE*i) % m
        measured = tuple(fiber.get(address,0) for fiber in fibers)
        assert measured == expected(i)
        triples.append(measured)
    counts = Counter(triples)
    reference = [1,1,4,6,24,36]
    assert set(counts)==set(SEQUENCE)
    assert [counts[v] for v in SEQUENCE]==[n*T//72 for n in reference]
    assert [triples[t] for t in (0,36,6,1)]==CORNERS
    # A real translation is multiplication of unit addresses, rather than adding offsets.
    high_indices = (0,72,144)
    centered = [-(1+BASE*i)%m for i in high_indices]
    assert len(set(centered))==3
    for t in range(72):
        shift=1+BASE*t
        new_points=[shift*v % m for v in centered]
        for p,fiber,k in zip(PRIMES,fibers,expected(t),strict=True):
            total = sum(fiber.get(v,0) for v in new_points)
            assert total == len(centered)*k
            # Three high places with integer gap four give this exact p-adic norm.
            assert F(p)**(4*total) == F(p)**(12*k)
    return dict(level=level,distinguished_negative_offsets=T,original_modulus=m,
                ordinary_orbit_lengths=[len(y) for y in fibers],distinct_points=len(counts),
                concentrated_offsets_tested=72, counts_per_turn=reference)


def main():
    # A negative boundary: 72 does not index complete turns at level one.
    assert size_of_base_fiber(1)%72!=0
    runs=[check_level(s) for s in (3,4,5)]
    combinations=0
    for counts in product(range(5),repeat=4):
        if not any(counts):
            continue
        point=from_weights(counts,CORNERS)
        measured=barycentric(point)
        assert sum(measured)==1 and min(measured)>=0
        assert measured==tuple(F(n,sum(counts)) for n in counts)
        assert from_weights(measured,CORNERS)==point
        combinations+=1
    assert barycentric((1,1,0))[0]<0 and barycentric((0,1,1))[0]<0
    assert expected(66)==(1,-1,0)
    edges=[tuple(v[j]-CORNERS[0][j] for j in range(3)) for v in CORNERS[1:]]
    det=determinant(edges)
    assert det==8
    return dict(primes=PRIMES,pair_counts=PAIR_COUNTS,corner_offsets=[0,36,6,1],
                corners=CORNERS,edge_determinant=det,volume=str(F(abs(det),6)),
                exact_barycentric_round_trips=combinations,towers=runs)


if __name__=="__main__":
    data=json.dumps(main(),indent=2)+"\n"
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(data,encoding="utf-8")
    print(data,end="")
