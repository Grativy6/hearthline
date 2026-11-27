"""Exact finite controls for prime-weight recovery and interpolation.

Logarithms of positive rationals are stored as rational coefficient vectors in
log(prime). Decimal arithmetic is used only to display values and check curved
inequalities; equality of the reconstruction and the entropy balance is exact.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import argparse, json


@lru_cache(maxsize=None)
def factors(n):
    result = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            result.append((p,e))
        p += 1
    if n > 1:
        result.append((n,1))
    return tuple(result)


def combine(*weighted):
    result = {}
    for scalar, vector in weighted:
        for p,value in vector.items():
            result[p] = result.get(p,F(0)) + scalar*value
    return {p:v for p,v in result.items() if v}


@lru_cache(maxsize=None)
def logr(x):
    x = F(x)
    assert x>0
    return combine((1,dict(factors(x.numerator))),(-1,dict(factors(x.denominator))))


@lru_cache(maxsize=None)
def mark(d,q,n):
    if n % q != 1 % q or len(factors(n))!=1:
        return {}
    p,_ = factors(n)[0]
    value = pow(n,(d-1)//2,d)
    assert value in (0,1,d-1)
    chi = -1 if value==d-1 else value
    return {p:F(1-chi)} if chi!=1 else {}


@lru_cache(maxsize=None)
def phi(q):
    return sum(gcd(q,i)==1 for i in range(1,q+1))


@lru_cache(maxsize=None)
def integrated(d,q,x):
    x=F(x)
    return combine(*((max(x-n,0)/n,mark(d,q,n)) for n in range(1,int(x)+1)))


@lru_cache(maxsize=None)
def raw(d,q,x):
    # The additive normalizing constant cancels in every compared expression.
    x=F(x)
    return combine((1/x,integrated(d,q,x)),(-F(1,phi(q)),logr(x)))


def entropy(a,b,y,x,z):
    return combine((a*y/x,logr(y/x)),(b*z/x,logr(z/x)))


@lru_cache(maxsize=None)
def decimal_log(n):
    return Decimal(n).ln()


def decimal(f):
    return Decimal(f.numerator)/Decimal(f.denominator)


def evaluate(vector):
    return sum((decimal(r)*decimal_log(p) for p,r in vector.items()),Decimal(0))


def interval_check(d,q,y,x,z):
    y,x,z=map(F,(y,x,z))
    a,b=(z-x)/(z-y),(x-y)/(z-y)
    assert a+b==1 and a*y+b*z==x
    gap=combine((a,integrated(d,q,y)),(b,integrated(d,q,z)),(-1,integrated(d,q,x)))
    active=[n for n in range(1,int(z)+1) if y<n<z and mark(d,q,n)]
    tents=combine(*((min(a*(n-y),b*(z-n))/n,mark(d,q,n)) for n in active))
    assert gap==tents
    if y<x<z:
        assert bool(gap)==bool(active)
    j=entropy(a,b,y,x,z)
    net=combine((1,raw(d,q,x)),(-a*y/x,raw(d,q,y)),(-b*z/x,raw(d,q,z)))
    assert net==combine((F(1,phi(q)),j),(-1/x,tents))
    mass=(x-y)*(z-x)
    # These two comparisons alone use rounded transcendental evaluations.
    value=evaluate(j)
    assert decimal(mass/(2*x*z))-Decimal('1e-55') <= value <= decimal(mass/(2*x*y))+Decimal('1e-55')
    return active,j,tents,net


def board_readout(x,width):
    y,z=x-width,x+width
    active,j,gap,net=interval_check(7,8,y,x,z)
    coeff=mark(7,8,x)
    if coeff:
        p,c=next(iter(coeff.items()))
        label=('' if c==1 else str(c)+' ')+'log '+str(p)
    else:
        label='0'
    return dict(x=x,width=width,marks=active,label=label,correction=float(evaluate(j)/4),
                cost=float(evaluate(gap)/x),net=float(evaluate(net)))


def mesh_controls():
    total=0
    for k in range(1,5):
        for n in range(1,71):
            y,z=F(n**k),F((n+1)**k)
            for h in range(17):
                x=y+(z-y)*F(h,16)
                assert x<=16*y
                assert ((x-y)*(z-x))**2 <= 225**2*x**3
                total+=1
    for n in range(1,151):
        y,z=F(n**5),F((n+1)**5)
        x=(y+z)/2
        assert (z-y)**2/(8*z*x) >= F(1,8192*n*n)
    return {"power_grid_cells":total,"fifth_midpoint_bounds":150}


def main():
    recovered,frames,sign_cases,positive_marks=0,0,0,0
    for d,q in ((7,8),(23,8),(31,16),(47,24)):
        for m in range(2,129):
            left,middle,right=(integrated(d,q,F(m+t)) for t in (-1,0,1))
            assert combine((m,left),(-2*m,middle),(m,right))==mark(d,q,m)
            recovered+=1
            _,_,_,direct=interval_check(d,q,m-1,m,m+1)
            sign=evaluate(direct)
            is_mark=bool(mark(d,q,m))
            assert (sign<0)==is_mark and (sign>0)==(not is_mark)
            sign_cases+=1
            positive_marks+=int(is_mark)
        for y in range(1,39):
            for size in range(1,10):
                for phase in (F(0),F(1,4),F(1,2),F(2,3),F(1)):
                    interval_check(d,q,y,y+size*phase,y+size)
                    frames+=1
    assert [n for n in range(1,18) if mark(7,8,n)]==[17]
    assert mark(7,8,17)=={17:F(2)} and mark(7,8,25)=={} and mark(7,8,49)=={7:F(1)}
    assert interval_check(7,8,16,17,18)[2]=={17:F(1,17)}
    assert interval_check(7,8,48,49,50)[2]=={7:F(1,98)}
    d=1764839
    assert factors(d)==((d,1),) and d%18480==9239 and d%17==1
    assert mark(d,18480,d*d)=={d:F(1)}
    checked_board = [board_readout(x,r) for x in range(9,121) for r in (1,4,8)]
    return {"exact_three_reading_recoveries":recovered,"exact_chord_entropy_controls":frames,
            "checked_raw_signs":sign_cases,"positive_marks_in_sign_test":positive_marks,
            "board_controls":len(checked_board),"arithmetic_witnesses":{
                "17":"2 log(17)","25":"0","49":"log(7)",
                "retained_prime":d,"retained_square":d*d,"weight":"log(1764839)"},
            "calibrated_midpoints":[board_readout(n,1) for n in (17,25,49)],**mesh_controls()}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--board",action="store_true",help="Return every displayed setting.")
    args=parser.parse_args()
    with localcontext() as precision:
        precision.prec=72
        result=[board_readout(x,r) for x in range(9,121) for r in (1,4,8)] if args.board else main()
    rendered=json.dumps(result,indent=2)+"\n"
    if args.output:
        args.output.write_text(rendered,encoding="utf-8")
    print(rendered,end="")
