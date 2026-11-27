"""Exact finite controls for multiplicity cancellation and the variable-degree proof."""
from fractions import Fraction as F
from itertools import product
from math import ceil, comb
import argparse
import json


def multiply(left, right):
    a = [0] * (len(left) + len(right) - 1)
    for i, c in enumerate(left):
        for j, d in enumerate(right):
            a[i + j] += c*d
    return a


def derivative(p):
    return [i*c for i, c in enumerate(p) if i] or [0]


def first(p):
    return next(((i, a) for i, a in enumerate(p) if a), None)


def family(marks):
    p = [1]
    for order, slope in marks:
        p = multiply(p, [0]*order + [1, slope])
    return p


def compare_families():
    families = list(product(product(range(3), [-1, 0, 2]), repeat=2))
    counts = dict(matched=0, unmatched=0, changed_isolated_value=0, redistributed_order=0)
    for a, b in product(families, repeat=2):
        f, g = family(a), family(b)
        n1, n2 = multiply(derivative(f), g), multiply(derivative(g), f)
        size = max(len(n1), len(n2))
        num = [v-w for v,w in zip(n1+[0]*(size-len(n1)), n2+[0]*(size-len(n2)))]
        den = multiply(f, g)
        ni, di = first(num), first(den)
        m, n = sum(i for i,j in a), sum(i for i,j in b)
        assert di == (m+n, 1)
        if m == n:
            counts["matched"] += 1
            if [i for i,j in a] != [i for i,j in b]:
                counts["redistributed_order"] += 1
            assert ni is None or ni[0] >= di[0]
            filled = F(ni[1], di[1]) if ni is not None and ni[0] == di[0] else F(0)
            expected = sum(c for _,c in a) - sum(c for _,c in b)
            assert filled == expected
            raw = (F(derivative(f)[0], f[0]) if f[0] else 0) - (F(derivative(g)[0],g[0]) if g[0] else 0)
            counts["changed_isolated_value"] += raw != filled
        else:
            counts["unmatched"] += 1
            assert ni == (di[0]-1, m-n)
    return counts


def board():
    panels = {}
    for k, percent in product([5,7,17,47,577,2663],[51,60,75]):
        beta = F(percent,100)
        half_step = F(1, 2*k)
        horizon = ceil((1-beta)/half_step)
        edges = [max(beta, 1-j*half_step) for j in range(horizon+1)]
        assert edges[0] == 1 and edges[-1] == beta and (len(edges)<2 or edges[-2] > beta)
        for before, after in zip(edges, edges[1:]):
            count_exponent = min(1, before+half_step)
            assert count_exponent-F(1,k) <= after and after >= beta
            assert after == max(beta,before-half_step)
        panels[str(k)+"/"+str(percent)] = [str(x) for x in edges]
    return panels


def check_gaps():
    trials=0
    for k in [1,2,5,7,17,47,577,2663]:
        for n in range(1,11):
            y, z = n**k, (n+1)**k
            # The binomial expansion checks the increment independently of the inductive proof.
            assert z-y == sum(comb(k,j)*n**j for j in range(k))
            assert z-y <= 2**k*n**(k-1)
            for x in [y,(2*y+z)//3,(y+2*z)//3,z]:
                assert max(x-y,z-x) <= z-y
                trials += 1
    return trials


def summary():
    panels=board()
    examples={}
    for k,percent in [(17,60),(47,75),(2663,51)]:
        row=panels[f"{k}/{percent}"]
        examples[f"{k}/{percent}"]={"passes":len(row)-1,"first_inner_edge":row[1],"target":row[-1]}
    return {"polynomial_families":compare_families(),"grid_positions":check_gaps(),
            "checked_transitions":sum(len(v)-1 for v in panels.values()),"examples":examples,
            "dyadic_normalized_quarter_turns":[0,1,0,-1]}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board",action="store_true")
    print(json.dumps(board() if parser.parse_args().board else summary(),indent=2))
