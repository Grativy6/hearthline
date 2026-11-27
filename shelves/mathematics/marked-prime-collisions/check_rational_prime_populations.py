"""Verify four-color arithmetic in a finite tower, using exact integers and fractions."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, gcd, isqrt
from pathlib import Path
import json
import sys


BASE=18480
PRIMES=(479,535919,665279)
G=(6,1,36)
BASE_ORDERS=(15,1,1)
OFFSETS=(0,36,6,1)
ODD_LANES=(0,0,6,1)
CORNERS=((-1,-1,-1),(-1,-1,1),(1,-1,0),(0,1,0))


def primes_to(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def primeside(value, index):
    p,g,o=PRIMES[index],G[index],BASE_ORDERS[index]
    modulus=2*g*BASE
    selected=(-1)%modulus
    conjugate=(-pow(-p,o,modulus))%modulus
    assert selected!=conjugate
    return -1 if value%modulus==selected else 1 if value%modulus==conjugate else 0


def lane_data(offsets=OFFSETS, odd_lanes=ODD_LANES, expected_rows=CORNERS):
    level=200
    l0,power=81,1
    while 3*power<=level:
        l0*=3
        power*=3
    odd=3*l0
    two=2**level
    full=BASE*odd*two
    radix=2*l0*3
    block=1
    while block<=14*l0:
        block*=2
    assert block<=28*l0 and two%block==0 and radix**5<=two//block
    shells=defaultdict(list)
    for digits in product(range(3),repeat=5):
        shells[sum(a*a for a in digits)].append(sum(a*radix**j for j,a in enumerate(digits)))
    macro=max(shells.values(),key=len)
    assert len(macro)==30
    g=1+BASE*odd
    candidates=[]
    for i,e in enumerate(macro):
        for c,t in enumerate(offsets):
            digit=odd*t%8
            exponent=block*e+digit
            assert exponent//block==e and exponent<two
            # Work in the original tower. This is the same CRT solution as specifying
            # the two residues directly, up to the full tower modulus.
            odd_correction=two*(odd_lanes[c]*pow(two,-1,odd)%odd)
            z=-pow(g,exponent,full)*(1+BASE*odd_correction)%full
            even_part=16*two
            assert z%even_part== -pow(g,exponent,even_part)%even_part
            assert z%(BASE*odd)==-(1+BASE*odd_lanes[c])%(BASE*odd)
            assert gcd(z,full)==1 and z%(72*BASE)==-(1+BASE*t)%(72*BASE)
            assert tuple(primeside(z,j) for j in range(3))==expected_rows[c]
            candidates.append((i,c,z))
    assert len({z for _,_,z in candidates})==len(candidates)
    return level,l0,full,block,macro,candidates


def admissible_for_all_assignments(candidates,p,full,l0):
    modulus=full
    while modulus%p==0:
        modulus//=p
    power=1
    hits_by_ratio=defaultdict(list)
    for i in range(1,l0):
        power=p*power%modulus
        hits_by_ratio[power].append(i)
        hits_by_ratio[-power%modulus].append(i)
    compatible_steps=0
    for e,c,start in candidates:
        inv=pow(start,-1,modulus)
        possibles=[]
        for e1,c1,v in candidates:
            if e1==e and c1!=c:
                continue
            for step in hits_by_ratio.get(v*inv%modulus,()):
                possibles.append((step,e1,c1))
        compatible_steps+=len(possibles)
        for i,e1,c1 in possibles:
            for j,e2,c2 in possibles:
                if i<j and (e1!=e2 or c1==c2):
                    raise AssertionError((p,e,c,i,j,e1,c1,e2,c2))
    return compatible_steps


def words(n):
    for a in range(n+1):
        for b in range(n-a+1):
            for c in range(n-a-b+1):
                yield (a,b,c,n-a-b-c)


def calculate(word):
    a,b,c,d=word
    n=sum(word)
    assert n>0
    return (Fraction(-a-b+c,n),Fraction(-a-b-c+d,n),Fraction(-a+b,n))


def barycentric(point):
    x,y,z=point
    return ((1-y-2*x-4*z)/8,(1-y-2*x+4*z)/8,(1-y+2*x)/4,(1+y)/2)


def main():
    s,l0,full,block,macros,candidates=lane_data()
    stepcounts={p:admissible_for_all_assignments(candidates,p,full,l0) for p in primes_to(101)}
    position={(e,c):z for e,c,z in candidates}
    measured=set()
    example=(3,6,8,13)
    for word in words(30):
        labels=[c for c,n in enumerate(word) for _ in range(n)]
        actual=[position[e,c] for e,c in enumerate(labels)]
        signs=[[primeside(z,j) for z in actual] for j in range(3)]
        point=tuple(Fraction(sum(v),30) for v in signs)
        assert point==calculate(word)
        assert barycentric(point)==tuple(Fraction(n,30) for n in word)
        measured.add(point)
        if word==example:
            example_norms=[Fraction(p)**(4*sum(v)) for p,v in zip(PRIMES,signs,strict=True)]
    assert len(measured)==comb(33,3)==5456
    assert example_norms==[Fraction(1,479**4),Fraction(1,535919**16),Fraction(665279**12)]
    # Same three actual rational norms in this sample. Only the third unsigned ledger changes.
    half=[position[e,0 if e<15 else 1] for e in range(30)]
    # Translating the all-negative-unit population by 24 preserves every ratio. The tag
    # construction controls the same finite-prime residues even when macro positions differ.
    empty=[position[e,0]*(1+24*BASE)%full for e in range(30)]
    def read(group):
        return [[primeside(z,j) for z in group] for j in range(3)]
    empty_rows,half_rows=map(read,(empty,half))
    assert [sum(y) for y in empty_rows]==[sum(y) for y in half_rows]==[-30,-30,0]
    assert (empty_rows[2].count(-1),empty_rows[2].count(1))==(0,0)
    assert (half_rows[2].count(-1),half_rows[2].count(1))==(15,15)
    # Direct negative boundary for merging three separate prime-two-safe odd components.
    odd_mod=full//(16*2**s)
    naive=[]
    for step in (0,60,120):
        v=pow(2,step,odd_mod)
        j=(v-1)*pow(16*2**s,-1,odd_mod)%odd_mod
        naive.append(-(1+16*2**s*j)%full)
    assert all(v%BASE==BASE-1 for v in naive)
    assert naive[1]*pow(naive[0],-1,odd_mod)%odd_mod==pow(2,60,odd_mod)
    assert naive[2]*pow(naive[0],-1,odd_mod)%odd_mod==pow(2,120,odd_mod)
    return dict(tower_level=s,l0=l0,radix_block=block,macros=len(macros),candidate_places=len(candidates),
                compatible_assignments=4**len(macros),primes_through=101,prime_count=len(stepcounts),
                all_exponents=[1,l0-1],compatible_single_steps=sum(stepcounts.values()),
                all_denominator_30_readings=len(measured),example_counts=example,
                example_readings=[str(v) for v in calculate(example)],example_norms=[str(v) for v in example_norms],
                equal_readings=["-1","-1","0"],third_high_counts=[[0,0],[15,15]],
                naive_union_failure=[60,120])


if __name__=="__main__":
    out=json.dumps(main(),indent=2)+"\n"
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(out,encoding="utf-8")
    print(out,end="")
