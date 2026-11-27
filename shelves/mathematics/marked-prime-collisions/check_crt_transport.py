"""Compare CRT lifts of a finite population with the exact minimum total signed imbalance."""
from collections import Counter
from itertools import combinations_with_replacement,product
from math import gcd
from pathlib import Path
import sys,json

def predicted(n,g,marks):
    d=gcd(n,2*g)
    bins=Counter(v%d for v in marks)
    cost=0
    for a in range(d):
        b=(a+g)%d
        if a==b:cost+=bins[a]%2
        elif a<b:cost+=abs(bins[a]-bins[b])
    return cost

def brute(n,g,marks):
    d=gcd(n,2*g);best=None
    for lift in product(*[range(v%d,2*g,d) for v in marks]):
        c=Counter(lift)
        loss=sum(abs(c[a]-c[a+g]) for a in range(g))
        best=loss if best is None else min(best,loss)
    return best

def main():
    cases=0
    for n in range(1,9):
        for g in range(1,9):
            for size in range(4):
                for marks in combinations_with_replacement(range(n),size):
                    assert predicted(n,g,marks)==brute(n,g,marks),(n,g,marks)
                    cases+=1
    probes={}
    for g in (8,48,72):
        d=gcd(72,2*g)
        rows=[]
        for b in range(9):
            marks=tuple(range(b,72,9))
            counts=Counter(v%d for v in marks)
            rows.append(dict(column=b,unavoidable_mass=predicted(72,g,marks),
                            mandatory_residues=[a for a in range(d) if counts[a]%2]))
        probes[g]=rows
    assert all(r['unavoidable_mass']==8 for row in probes.values() for r in row)
    return {'board_sizes':[1,8],'half_periods':[1,8],'totals':[0,3],'exhaustive_histograms':cases,
            'compatible_lifts':'all CRT-compatible target residues per mark',
            'uniform_column_lower_bounds':probes}
if __name__=='__main__':
    s=json.dumps(main(),indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(s,encoding='utf8')
    print(s,end='')
