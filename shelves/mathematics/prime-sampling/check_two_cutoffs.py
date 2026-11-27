"""Exact arithmetic for window recovery, finite auxiliaries and the fifth-gap test.

Run beside check_prime_power_bends.py. Formal logarithms are rational vectors
indexed by primes. Transcendentals are approximated only in the display checks.
"""
from decimal import Decimal,localcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial,gcd,isqrt,prod
from pathlib import Path
import argparse,json
from check_prime_power_bends import combine,logr,mark,evaluate,phi,factors


def is_prime(n):
    if n<2 or n%2==0:
        return n==2
    return all(n%d for d in range(3,isqrt(n)+1,2))


def sites(q,n):
    return range(1,n+1,q)


def raw_window_terms(d,q,x):
    x=F(x)
    return combine(*((F(1,n)-1/x,mark(d,q,n)) for n in sites(q,int(x))),
                   (-F(1,phi(q)),logr(x)))


def prime_weights(d,q,stop):
    return [(n,mark(d,q,n)) for n in sites(q,stop) if mark(d,q,n)]


def frames():
    return {"small":(8,99,8,7),"proof":(18480,129361,314160,194039)}


def quiet_candidates(q,N):
    out=[]
    for n in sites(q,N):
        fac=factors(n)
        if len(fac)==1 and fac[0][1]%2:
            p=fac[0][0]
            if p not in out:
                out.append(p)
    return list(out)


def finite_board():
    boards={}
    for name,(q,N,mod,c) in frames().items():
        bases=quiet_candidates(q,N)
        assert len(bases)==5
        found={}
        for v in range(10000):
            d=c+mod*v
            if d<=N or not is_prime(d):continue
            mask=sum((pow(n,(d-1)//2,d)==d-1)<<i for i,n in enumerate(bases))
            if mask in found:continue
            charges=prime_weights(d,q,N)
            code=prod(p**int(e) for _,weight in charges for p,e in weight.items())
            assert code==prod(bases[i] for i in range(5) if mask>>i&1)**2
            raw=combine((1,raw_window_terms(d,q,N+1)),(-1,raw_window_terms(d,q,N)))
            drift=combine((1,raw),(F(1,phi(q)),logr(F(N+1,N))))
            cleared=combine((N*(N+1),drift))
            assert cleared=={p:F(2) for i,p in enumerate(bases) if mask>>i&1}
            remaining=code;decoded=[]
            for p in bases:
                if remaining%p==0:
                    remaining//=p*p;decoded.append(p)
            assert remaining==1
            found[mask]={"mask":mask,"prime":d,"code":str(code),"factors":decoded,"reading":str(evaluate(drift))}
            if len(found)==32:break
        assert len(found)==32 and len({z["code"] for z in found.values()})==32
        for row in found.values():
            row["round"]={str(j):format(Decimal(row["reading"]),f".{j}f") for j in (3,6,9,12,15)}
            row["compatible"]={str(j):sorted(m for m in found if format(Decimal(found[m]["reading"]),f".{j}f")==row["round"][str(j)])
                               for j in (3,6,9,12,15)}
        boards[name]={"bases":bases,"q":q,"N":N,"auxiliary_modulus":mod,"class":c,"states":[found[i] for i in range(32)]}
    assert boards["small"]["states"][3]["prime"]==479 and boards["small"]["states"][3]["code"]=="485809"
    assert boards["proof"]["states"][3]["prime"]==11817959
    return boards


def windows():
    probes=(7,23,31,47,71,79,103,127,151,167)
    count=distinct=matches=0
    for q in (8,16,24):
        for a in (1,2,5,12,19,30):
            for b in (a+1,a+7,a+25,99):
                if a>=b:continue
                seen=[]
                for d in probes:
                    mass=prime_weights(d,q,b-1)
                    actual=combine((1,raw_window_terms(d,q,b)),(-1,raw_window_terms(d,q,a)))
                    corrected=combine((1,actual),(F(1,phi(q)),logr(F(b,a))))
                    factor=factorial(b)
                    logs=combine(*(((b-max(a,n))*(factor//max(a,n))*(factor//b),w) for n,w in mass))
                    assert logs==combine((factor**2,corrected))
                    base_set=set(logs)
                    for n in range(1,b):
                        fac=factors(n)
                        expected={}
                        if len(fac)==1:
                            p,e=fac[0]
                            if p in base_set and n%q==1 and (p%8==7 or e%2):
                                expected={p:F(1 if p%8==7 else 2)}
                        assert expected==mark(d,q,n)
                    seen.append((mass,actual,base_set));count+=1
                for l,r in combinations(seen,2):
                    assert (l[0]==r[0])==(l[1]==r[1])==(l[2]==r[2])
                    if l[0]==r[0]:matches+=1
                    else:distinct+=1
    return {"windows":count,"equal_pairs":matches,"distinguished_pairs":distinct}


def count_integral(d,q,u,v):
    u,v=F(u),F(v)
    points=[u]+[F(i) for i in range(int(u)+1,int(v)+1) if i<v]+[v]
    acc={}
    for s,t in zip(points,points[1:]):
        mass=combine(*((1,weight) for n,weight in prime_weights(d,q,int(s))))
        acc=combine((1,acc),((1/s-1/t),mass),(-F(1,phi(q)),logr(t/s)))
    return acc


def mean_drop_checks():
    total=0
    for d,q in ((7,8),(31,16),(47,24)):
        for y in range(1,33):
            for h in (1,3,7,12):
                z=F(y+h);x=F(y)+F(h,3);yq=F(y)
                a=(z-x)/(z-yq);b=(x-yq)/(z-yq)
                left=count_integral(d,q,yq,x);right=count_integral(d,q,x,z)
                e1=combine((1/(1/yq-1/x),left));e2=combine((1/(1/x-1/z),right))
                gap=(x-yq)*(z-x)/((z-yq)*x*x)
                direct=combine((1,raw_window_terms(d,q,x)),(-a*yq/x,raw_window_terms(d,q,yq)),(-b*z/x,raw_window_terms(d,q,z)))
                assert direct==combine((gap,e1),(-gap,e2))
                # Integrate min(a(t−y), b(z−t))/t in its two affine pieces.
                left_constant=a*(x-yq);right_constant=-b*(z-x)
                assert left_constant+right_constant==0
                uniform=combine((-a*yq,logr(x/yq)),(b*z,logr(z/x)))
                charge=combine((a*yq,logr(yq/x)),(b*z,logr(z/x)))
                assert charge==uniform
                total+=1
    return total


def packets():
    cases=total_sites=0
    for n in range(1,13):
        y=n**5;z=(n+1)**5;h=n**4;x=y+2*h
        adjustments={}
        for j in range(1,h+1):
            for band,mult in enumerate((1,-2,1)):
                site=y+j+band*h
                assert y<site<z and site not in adjustments
                adjustments[site]=mult*F(site,4*z)
        assert all(F(1,2)<=1+v<=F(5,4) for v in adjustments.values())
        assert sum(adjustments.values())==sum(v/site for site,v in adjustments.items())==0
        def measurement(cut):
            return sum((v*(F(1,site)-F(1,cut)) for site,v in adjustments.items() if site<=cut),F())
        assert measurement(y)==measurement(z)==0
        assert measurement(x)==F(h*(h+1),8*z*x)>=F(1,768*n*n)
        cases+=1;total_sites+=len(adjustments)
    return {"fifth_blocks":cases,"modified_atoms":total_sites}


def main():
    b=finite_board()
    return {"frames":{name:{"bases":v["bases"],"patterns":len(v["states"]),"largest_first_witness":max(s["prime"] for s in v["states"]),
                                   "two_mark_example":v["states"][3]} for name,v in b.items()},
            "prefix_tests":windows(),"exact_mean_and_tent_identities":mean_drop_checks(),"bounded_positive_packets":packets()}


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--board",action="store_true");ap.add_argument("--output",type=Path)
    args=ap.parse_args()
    with localcontext() as ctx:
        ctx.prec=74
        result=finite_board() if args.board else main()
    s=json.dumps(result,indent=2)+"\n"
    if args.output:args.output.write_text(s,encoding="utf8")
    print(s,end="")
