"""Exact finite controls for dyadic sampling, twist multiplicities, and bilateral tails.

Requires Python 3.10 or later, and uses only the standard library. The prime
window stops at 2**21. Infinite statements use the proofs cited in the paper.
"""
import argparse
import json
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def primes_below(limit):
    sieve = bytearray([1]) * limit
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(limit - 1) + 1):
        if sieve[p]:
            first = p*p
            sieve[first::p] = bytes((limit - 1 - first)//p + 1)
    return [p for p in range(2, limit) if sieve[p]]


def prime_windows(primes, modulus, residue, stop):
    by_block = [[] for _ in range(stop)]
    for p in primes:
        if p % modulus == residue:
            by_block[p.bit_length()-1].append(p)
    rows = []
    kept_primes = []
    mass_bound = Fraction()
    for k, block in enumerate(by_block):
        lower, upper = 1 << k, 1 << (k + 1)
        assert all(lower <= p < upper for p in block)
        quota = lower//(k+1)**3
        kept = block[:quota]
        count = len(kept)
        assert count == min(len(block), quota)
        assert all(gcd(p,modulus)==1 for p in kept)
        # In units of log(2), each term is <= (k+1)/2**k.
        upper_bound = Fraction(count*(k+1), lower)
        assert upper_bound <= Fraction(1,(k+1)**2)
        mass_bound += upper_bound
        kept_primes.extend(kept)
        rows.append({"k":k,"interval":[lower,upper],"available":len(block),"quota":quota,
                     "kept":count,"first":kept[0] if kept else None,
                     "last":kept[-1] if kept else None,"max_block_weight_in_log2_units":str(upper_bound)})
    # Starting the list at 2**j leaves at most 1/j units of log(2).
    # For this finite window, the telescoping cap subtracts 1/stop as well.
    for j in range(1,stop):
        tail = sum((Fraction(r["max_block_weight_in_log2_units"]) for r in rows[j:]), Fraction())
        assert tail <= Fraction(1,j) - Fraction(1,stop)
        cutoff = 1 << j
        before = sum(p < cutoff for p in kept_primes)
        assert before <= cutoff
    return {"modulus":modulus,"residue":residue,"cutoff_budgets_checked":stop-1,"available":sum(map(len,by_block)),
            "kept":len(kept_primes),"first":kept_primes[0] if kept_primes else None,
            "sum_of_weight_upper_bounds_in_log2_units":str(mass_bound),"blocks":rows}


def residue_controls():
    modulus, base, extra = 18480, 9239, 17
    candidates = [base + modulus*j for j in range(extra)]
    classes = {n % extra:n for n in candidates if gcd(n,modulus*extra)==1}
    assert set(classes)==set(range(1,17)) and classes[1]==194039
    # The real sign of the (real-normalized) residue is exactly U-T when 0<x<1.
    comparisons = 0
    for denominator in range(2,18):
        for numerator in range(1,denominator):
            x = Fraction(numerator,denominator)
            for first in range(6):
                for second in range(6):
                    residue = Fraction(first-second,3840) / (x*(1-x))
                    assert (residue>=0)==(first>=second)
                    assert (residue==0)==(first==second)
                    comparisons += 1
    # Equal totals hide an exchange between two individual characters.
    assert sum((2,0))==sum((0,2)) and (2,0)!=(0,2)
    return {"modulus":modulus,"original_class":base,"extra_prime":extra,
            "refined_modulus":modulus*extra,"representatives":classes,
            "real_residue_comparisons":comparisons,
            "equal_totals_different_labels":[[2,0],[0,2]]}


def tail_controls():
    # Symmetric integer law with mass 2**(-n)/2 at each of n and -n.
    # Let v = exp(h). Its transform is the sum of two geometric series.
    v = Fraction(3,2)
    def geometric(r):
        assert 0<=r<1
        return r/(1-r)
    both = (geometric(v/2) + geometric(1/(2*v)))/2
    assert both==Fraction(7,4)
    # At h=log(2) each n contributes at least 1/2 from the positive atom.
    for n in range(1,129):
        assert Fraction(1,2**(n+1))*2**n==Fraction(1,2)
    # In the one-sided law, at log(2) the reflected tail is summable.
    assert geometric(Fraction(1,4)) == Fraction(1,3)
    return {"symmetric_mgf_at_log_3_over_2":str(both),
            "positive_atom_contribution_at_log_2":"1/2 for every n >= 1",
            "one_sided_reflected_endpoint_at_log_2":"1/3"}


def square_mesh_controls():
    checked = 0
    for whole in range(1,129):
        for part in range(32):
            root = Fraction(32*whole+part,32)
            x = root**2
            next_root = (root.numerator+root.denominator-1)//root.denominator
            jump = next_root**2-x
            assert 0 <= jump <= 3*root
            assert 13*jump/x <= 39/root
            checked += 1
    return {"exact_rational_square_root_positions": checked,
            "relative_interpolation_constant": 39}


def main():
    stop=21
    primes=primes_below(1<<stop)
    frames=[prime_windows(primes,q,a,stop) for q,a in ((8,7),(18480,9239),(314160,194039))]
    assert frames[0]["first"]==2063
    assert frames[2]["first"]==1764839
    assert all(p%18480==9239 and p%17==1 for p in primes if p%314160==194039)
    return {"exclusive_sieve_limit":1<<stop,"primes_tested":len(primes),
            "progressions":frames,"arithmetic":residue_controls(),"boundary":tail_controls(),"square_mesh":square_mesh_controls()}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    text=json.dumps(main(),indent=2)+"\n"
    if args.output:
        args.output.write_text(text,encoding="utf8")
    print(text,end="")
