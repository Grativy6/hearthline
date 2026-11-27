"""Independent arithmetic for the first incompatible prime and the two-probe readout."""
from math import gcd, isqrt, lcm
from pathlib import Path
import json,sys

from check_full_prime_scans import BASE, actual_sides, local_order, read
from check_rational_prime_populations import lane_data, primeside


def primes_below(n):
    sieve=bytearray([1])*n
    sieve[0:2]=bytes(2)
    for q in range(2,isqrt(n-1)+1):
        if sieve[q]:
            sieve[q*q::q]=bytes((n-1-q*q)//q+1)
    return [q for q in range(2,n) if sieve[q]]


def prime_screen():
    primes=primes_below(100000)
    units=[x for x in range(BASE) if gcd(x,BASE)==1]
    assert len(units)==3840 and all(pow(x,60,BASE)==1 for x in units)
    candidates=[]
    for p in primes:
        if gcd(p,BASE)!=1 or pow(p,4619,9239)!=9238:
            continue
        order=next((e for e in (1,3,5,15) if pow(-p,e,BASE)==1),None)
        if order is None:continue
        quotient,rem=divmod(p**order+1,BASE)
        assert rem==0
        g=gcd(5184,quotient)
        assert gcd(6,quotient//g)==1
        candidates.append((p,order,g))
    first_exit=next(row for row in candidates if 72%(2*row[2]))
    first_double=next(row for row in candidates if row[2]==72)
    assert first_exit==(72959,15,48) and first_double==(97919,15,72)
    excluded=[(p,pow(p,4619,9239)) for p in (10799,26879,53759)]
    assert all(v==1 for _,v in excluded)
    return len(primes),candidates,excluded


def experimental_boards():
    offsets=tuple(9*j for j in range(8))
    rows=tuple(tuple(primeside(-(1+BASE*u),p) for p in range(3)) for u in offsets)
    stage,_,mod,_,_,places=lane_data(offsets,(0,)*8,rows)
    table={(i,c):v for i,c,v in places}
    # Select independently built unit representatives at different macro indices.
    cases=[('one',1,[table[j,j] for j in range(8)]),
           ('three',3,[table[8*i+j,j] for i in range(3) for j in range(8)]),
           ('reverse',3,[table[29-8*i-j,j] for i in range(3) for j in range(8)])]
    sensors={p:[actual_sides(p,local_order(p,BASE),g,a) for a in range(2*g)]
             for p,g in [(72959,48),(97919,72),(479,6),(665279,36),(535919,1)]}
    results=[]
    snapshot=None
    for name,copies,marks in cases:
        profiles={p:[] for p in sensors}
        parity_checks=0
        for t in range(289):
            items=[v*(1+BASE*t)%mod for v in marks]
            assert len(set(items))==8*copies
            for p,ss in sensors.items():
                val=tuple(sum(read(v,s) for v in items) for s in ss)
                profiles[p].append(val)
                if p in (479,665279,535919):
                    assert not any(val)
                else:
                    g=len(ss)//2;assert val[g:]==tuple(-x for x in val[:g])
            s96=profiles[72959][-1];s144=profiles[97919][-1]
            for a in range(24):
                assert (s96[a]==s96[a+24]==0) == (a%3!=t%3)
                assert (s96[a]+s96[a+24])%2 == (1 if a%3==t%3 else 0)
                parity_checks+=1
            assert [v!=0 for v in s144]==[a%9==t%9 for a in range(144)]
        one,two=profiles[72959],profiles[97919]
        both=set(zip(one[:-1],two[:-1],strict=True))
        cheaper={(one[t],two[t][t%3]==0,two[t][t%3+3]==0) for t in range(288)}
        assert len(set(one[:-1]))==96 and len(set(two[:-1]))==144
        assert len(both)==len(cheaper)==288 and one[0]==one[288] and two[0]==two[288]
        assert one[0]==one[96] and two[0]!=two[96]
        assert two[0]==two[144] and one[0]!=one[144]
        assert one[48]==tuple(-x for x in one[0])
        assert [v!=0 for v in one[48]]==[v!=0 for v in one[0]]
        for s in range(288):
            for t in range(s):
                assert (one[s]==one[t])==(s%96==t%96)
                assert (two[s]==two[t])==(s%144==t%144)
        results.append(dict(name=name,counts=copies,period_96=96,period_144=144,
                            combined=len(both),short_read=len(cheaper),parity_checks=parity_checks))
        if name=='one':
            snapshot={'base':BASE,'prime_96':72959,'prime_144':97919,
                      'marks':[[int(z%(96*BASE)),int(z%(144*BASE))] for z in marks],
                      'local_orders':[15,15],'base_signed':[list(one[0]),list(two[0])]}
    return stage,len(places),results,snapshot


def main():
    n,candidates,excluded=prime_screen()
    stage,places,results,snapshot=experimental_boards()
    return {'tested_primes_below_100000':n,'inert_odd_order_cases':candidates,'split_exclusions':excluded,
            'least_incompatible':72959,'least_period_144':97919,'tower_level':stage,'candidate_places':places,
            'experiments':results,'joint_period':lcm(96,144),'board_example':snapshot}


if __name__=='__main__':
    text=json.dumps(main(),indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(text,encoding='utf8')
    print(text,end='')
