"""Exact site, degree, period and size accounting on long compressed examples."""
from collections import Counter
from fractions import Fraction
from math import isqrt
from random import Random
assert __debug__


def group(d,n,e,R,S,z,levels,f,u,v,g,ell,r,b,J,D,B):
    # z counts single positions that still need row coefficients.
    # levels contains only core slots, counting the external row separately.
    unit=4*d
    def up(t): return ((t+unit-1)//unit)*unit
    def add(k,s,t):
        nonlocal n,R,S
        assert min(s,t)>=3
        n+=k
        R+=k*s
        S+=k*t

    def pair_slots(k,start,stop):
        assert 0<=k<=(stop-start)*d
        return k*(start*d+1)+k*(k-1)//2

    def L(k,start,stop):
        nonlocal n,R,S
        if k:
            p=pair_slots(k,start,stop)
            n+=k
            R+=k*d+p
            S+=p

    def add_frame():
        for i in range(1,d):
            t=3 if i==1 else 13+i
            yield t
    # 2d core rows plus d empty positions.
    mslots=sum(add_frame())
    mweight=mslots+(d-1)**2
    lslots=pair_slots(d-1,100,101)
    for i in range(1,3*d+1):
        t=100+4*i
        p=d+t-(4 if i<=2*d else 3)
        add(1,3 if i<=2*d else 4,t)
        n+=2*(d-1)*p
        R+=(mweight+lslots+d*(d-1))*p
        S+=(mslots+lslots)*p
    for s,t in ((4,4),(4,5)):
        add(v,s,t+1)
        levels[d+t-s]+=v
    for s,t in ((3,5),(5,5)):
        add(u,s+1,t)
        levels[d+t-s]+=u
    rem={p:(c if p==1 else c%(2*d)) for p,c in levels.items()}
    adjust=(-e-sum(p*k for p,k in rem.items()))%d
    add(1,d+5-adjust,5)
    z[0]+=1
    tags=(-sum(rem.values()))%d
    add(tags,4,4)
    z[0]+=tags
    rem[d]+=tags
    even=2*((d-1)//2)
    rest=e+adjust+sum((p-even)*k for p,k in rem.items())
    assert rest%d==0 and min(rem)>=d-1
    deriv=rest//d*(1 if d==2 else 2*d-1)
    n+=deriv
    z[0]+=deriv
    assert 2*deriv<=4*B+J+200*d+32*d*(1+isqrt(2*B))
    for j,t in enumerate(z+[f]):
        if j==2: n+=t//(2*d)*2*d
        else: add(t//(2*d)*2*d,3,3+j)
        L(t%(2*d),101+2*j,103+2*j)
    # Odd actions remove 2u positives and 2v negatives.
    def need(): return g-R+2*u,g+ell-r+d-e-S+2*v
    a0,b0=need()
    assert (a0-b0)%d==0 and (b-n)%2==0
    # All initial determinant exponents on the core, taken together,
    # are even. The desired exponent b+2 is odd.
    core=(d*n+d+r-ell)-(R-2*u)+(S-2*v)+e
    assert core%(2*d)==0
    assert core+d*(b-n)-a0+b0==d*(b+2)
    pairs=1+((b-n)//2-1)%(2*d)
    L(2*(pairs-1),107,111)
    repeats=((b0-a0+2*d*pairs)//d)%4
    tM=9 if d==2 else sum(range(20*d+1,21*d+1))
    tL=pair_slots(3*d,111,114)
    n+=4*d*repeats
    R+=repeats*(tM+tL+4*d*d-d)
    S+=repeats*(tM+tL)
    T=120*d+1
    K=T+1+(need()[1]-2*T-1)%(8*d)
    assert T<K<=130*d
    n+=2
    R+=2*d+T+K
    S+=T+K
    a0,b0=need()
    assert a0%(4*d)==b0%(8*d)==(b-n)%(4*d)==0
    assert min(R,S)>=3*(n-deriv-f//(2*d)*2*d)
    c=20*J+23*D+20000*d**4
    assert max(0,max(R,S)-c)**2<=(224*d)**2*2*D
    reserves=2*up(R)+4*d
    remsites=b-n-reserves-2*a0-b0
    assert remsites+b0//2>=remsites and (remsites+b0//2)%(4*d)==0
    assert n+reserves+2*a0+b0<=3*g+9*J+13*d+6+deriv+f
    assert b0>=g-21*J-23*D-20000*d**4-13*d-224*d*(1+isqrt(2*D))
    assert a0>=u-1 and b0>=v-1 and remsites>=0 and remsites%(4*d)==0
    assert R+a0-2*u==g and S+b0-2*v==g+ell-r+d-e
    assert (d+1)*b-(2*ell+f)-g+(g+ell-r+d-e)+e==d*(b+2)
    return Fraction(max(R,S),g),Fraction(remsites,g),repeats


def trial(d,rng):
    U=10**22*d**9
    e=rng.randrange(13*(d-1))
    z=[0,0]
    levels=Counter()
    h=t=K=ell=r=excess=0
    for _ in range(10):
        neg=rng.randrange(1,10)
        pos=2 if neg==1 else rng.randrange(neg+2)
        i=rng.randrange(min(1,pos)+1)
        j=rng.randrange(2)
        count=rng.randrange(10**18*d**9)
        if i==j==1 and (pos,neg) in [(2,1),(1,2)]: continue
        z[i]+=count if i==j else 0
        h+=pos*count
        t+=neg*count
        K+=count
        excess+=count*max(0,neg-2)
        ell+=i*count
        r+=j*count
        levels[d+neg-pos]+=count
    l1=U
    l2=l1+d-e+h-t
    h+=2*l1+l2
    t+=l1+2*l2
    r+=l1+l2
    ell+=l1+l2
    assert t-h==d-e
    g=h-ell
    f=rng.randrange(10**19*d**9)
    b=d+ell+r+f
    if not b%2:
        b+=1
        f+=1
    D=2*g+d-e-ell
    J=D+ell-r
    B=excess
    assert K<=J and 2*J>=D>=B
    assert sum(z)<=D and g-l1<=J and t-r-l2<=2*J
    assert levels[1]<=J
    u=1+rng.randint(0,min(J,g-l1))
    v=1+rng.randint(0,min(J,J+D+2-u,t-r-l2))
    assert u+v<=J+D+3
    # Variables u,v model permitted tail lengths. These counts are
    # arithmetic inputs and do not assert positive source multiplicity.
    return group(d,K,e,5*K+g-l1,5*K+t-r-l2,z,levels,f,u,v,g,ell,r,b,J,D,B)


if __name__=="__main__":
    rng=Random(713)
    for d in (2,3,4,7,16,39,80,161):
        items=[trial(d,rng) for _ in range(400)]
        assert {c for a,b,c in items}=={1,3}
        print("d",d,"tests",len(items),"max cost per million",int(10**6*max(a for a,b,c in items)),
              "min unused per million",int(10**6*min(b for a,b,c in items)))
