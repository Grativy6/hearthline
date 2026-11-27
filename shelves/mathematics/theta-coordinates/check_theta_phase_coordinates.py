"""Exact finite controls for ordered Heisenberg shifts and phase selection."""
from functools import lru_cache
from itertools import product
from math import gcd
from fractions import Fraction as F
import argparse,json


def add(x,y,p):
    return ((x[0]+y[0])%p,(x[1]+y[1])%p)


def rho(row,v,p):
    q,k=v
    return (row+q)%p,(q*k*pow(2,-1,p)+k*row)%p


def signed(row,v,p):
    q,k=v
    return (row+q)%p,(q*k+k*row)%p


def direct(a,b,x,p):
    row,e=rho(0,x,p)
    row,f=signed(row,a,p)
    row,g=rho(row,b,p)
    return row,(e+f+g)%p


def pairing(y,x,p):
    return ((y[1]*x[0]-y[0]*x[1])*pow(2,-1,p))%p


def predicted(a,b,x,p):
    shift=add(a,b,p)
    site=add(x,shift,p)
    q,k=a
    phase=(q*k*pow(2,-1,p)+pairing(b,a,p)+pairing(shift,x,p))%p
    row,ordinary=rho(0,site,p)
    return row,(ordinary+phase)%p


def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return a


def divide(a,b):
    a=trim(a);b=trim(b)
    assert b[-1]==1
    q=[0]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        i=len(a)-len(b);v=a[-1];q[i]=v
        for j,c in enumerate(b):a[i+j]-=v*c
        a=trim(a)
    return trim(q),a


@lru_cache(None)
def cyclotomic(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            a,r=divide(a,cyclotomic(d));assert r==[0]
    return tuple(a)


def normalize(counts,m):
    return tuple(divide(counts,cyclotomic(m))[1])


def shift_histogram(hist,k):
    m=len(hist);k%=m
    return [hist[(i-k)%m] for i in range(m)]


def all_operators():
    checked=0
    for p in [3,5,7]:
        field=list(product(range(p),repeat=2))
        for a,b,x in product(field,repeat=3):
            assert direct(a,b,x,p)==predicted(a,b,x,p)
            checked+=1
    sites=[direct((0,j),(1,0),(4,0),5) for j in range(5)]
    assert sites==[(0,(-j)%5) for j in range(5)]
    hist=[0]*5
    for _,power in sites:hist[power]+=1
    assert normalize(hist,5)==(0,)
    swapped=[direct((1,0),(0,1),(0,0),5),direct((0,1),(1,0),(0,0),5)]
    assert swapped==[(1,1),(1,0)]
    return {"operator_triples":checked,"reversed_at_zero":swapped,"five_same_rows":sites,
            "exact_sum":0,"sum_of_complex_norms":5}


def selector(m,coeff,u,h):
    # First construct ordinary samples F(x) in the power basis of a primitive m-th root.
    samples=[]
    for x in range(m):
        counts=[0]*m
        for k,c in enumerate(coeff):counts[(-k*x)%m]+=c
        samples.append(counts)
    result=[]
    for x in range(m):
        out=[0]*m
        for g in range(m):
            terms=shift_histogram(samples[(x+g)%m],h*u*g)
            out=[a+b for a,b in zip(out,terms)]
        result.append(normalize(out,m))
    return result


def projected_cases():
    checks=0
    for m in [1,2,3,4,5,7,8,12,17]:
        c=[((k*k+3*k+2)%7)-3 for k in range(m)]
        for h in [1,-1,2]:
            got=[]
            for u in range(m):
                k=(h*u)%m
                out=selector(m,c,u,h)
                for x in range(m):
                    wanted=[0]*m;wanted[(-k*x)%m]=m*c[k]
                    assert out[x]==normalize(wanted,m)
                    checks+=1
                got.append(k)
            assert len(set(got))==m//gcd(h,m)
    # Every subset of the five channels, including the empty and full sets.
    # Add a repeated probe when possible. For each missing k the actual sampled character
    # vector F(x)=ζ^(-kx) must give the same retained readings as the zero function.
    subsets=hidden=0;m=5
    for mask in range(1<<m):
        sensors=[j for j in range(m) if mask>>j&1]
        if sensors:sensors+=[sensors[0]]
        visible=[]
        for k in range(m):
            c=[int(j==k) for j in range(m)]
            detected=any(any(value!=(0,) for value in selector(m,c,u,1)) for u in sensors)
            assert detected==(k in sensors)
            visible.append(detected);hidden+=not detected
        assert all(visible)==(mask==(1<<m)-1)
        subsets+=1
    return {"point_values":checks,"five_channel_subsets":subsets,"missing_mode_witnesses":hidden,
            "nonprimitive_four_channel_probe":[0,2,0,2],"reverse_seventeen_channel_5":(-5)%17}


def board():
    rows=[]
    for c,g,e in product([-2,0,2],[100,25,1,0,-1,-25,-100],[-1,0,1]):
        a,b=F(300+c*g,100),F(300-c*g,100)
        plus,minus=a+F(e,100),b-F(e,100)
        first=(plus+minus)/2
        assert first==3
        second=(plus-minus)/(2*F(g,100)) if g else None
        if g:
            assert second==c+F(e,g)
        rows.append(dict(coeff=c,gain=g,error=e,exact=[str(a),str(b)],recorded=[str(plus),str(minus)],
                         first=str(first),second=None if second is None else str(second)))
    return rows


def anchor_matrices():
    good=blind=exact_bounds=0
    for a,b,p,q in product([F(1),F(-1),F(1,4),F(0)],[F(1),F(-1,100),F(1,4),F(0)],[-2,1,3],[-1,1,2]):
        for c,d in product([-2,0,2],repeat=2):
            r,s=(a*c+b*d)/p,(a*c-b*d)/q
            if a: assert (p*r+q*s)/(2*a)==c
            if b: assert (p*r-q*s)/(2*b)==d
            if a and b:
                for v,w in [(F(3,5),F(-2,3)),(F(0),F(1)),(F(-7),F(1,100))]:
                    u=(p*v+q*w)/(2*a);z=(p*v-q*w)/(2*b)
                    assert ((a*u+b*z)/p,(a*u-b*z)/q)==(v,w)
                good+=1
            else:
                otherc=c if a else c+1;otherd=d if b else d+1
                assert ((a*otherc+b*otherd)/p,(a*otherc-b*otherd)/q)==(r,s)
                blind+=1
            if b:
                for er,es in product([F(-1,100),F(0),F(1,100)],repeat=2):
                    recovered=(p*(r+er)-q*(s+es))/(2*b)
                    bound=(abs(p)*abs(er)+abs(q)*abs(es))/(2*abs(b))
                    assert abs(recovered-d)<=bound
                    if abs(recovered-d)==bound:exact_bounds+=1
    # Larger Fourier matrices include row and column root-of-unity factors.
    large=0
    for m in [1,3,4,5,8,17]:
        for blind_at in [None,m//2]:
            amplitudes=[F(k+1,k+2) if k!=blind_at else F(0) for k in range(m)]
            coeff=[(-1)**k*(k+2) for k in range(m)]
            gain=[F((-1)**j*(j+2),j+1) for j in range(m)]
            rowphase=[2*j+1 for j in range(m)];colphase=[k*k-1 for k in range(m)]
            raw=[]
            for j in range(m):
                h=[F(0)]*m
                for k in range(m):
                    h[(-k*j+colphase[k]-rowphase[j])%m]+=coeff[k]*amplitudes[k]/gain[j]
                raw.append(h)
            for k in range(m):
                v=[F(0)]*m
                for j in range(m):
                    h=shift_histogram(raw[j],j*k+rowphase[j]-colphase[k])
                    v=[x+gain[j]*y for x,y in zip(v,h)]
                assert normalize(v,m)==(m*amplitudes[k]*coeff[k],)
                large+=1
    return dict(invertible_two_mode_inputs=good,blind_two_mode_inputs=blind,
                sharp_error_bounds=exact_bounds,other_calibrated_modes=large)


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--board",action="store_true")
    if parser.parse_args().board:
        result=board()
    else:
        result={"operator":all_operators(),"selectors":projected_cases(),"anchor_matrices":anchor_matrices(),
                "board_states":len(board())}
    print(json.dumps(result,indent=2))


if __name__=="__main__":main()
