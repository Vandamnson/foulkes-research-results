"""Evaluate (4) by cycles in the occupied groups, with a separate P alternant.

For a fixed legal interval of second rows, every cycle term uses its own top
weight and is truncated only beyond the highest requested second row.
"""
from collections import Counter
from functools import cache
from itertools import permutations
from math import comb, factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-lift"))
from column import direct, binary
from cycle import alpha
from characters import partitions
assert __debug__


@cache
def extract(tau,ex1,ex2,factors):
    # P part e_ex1 e_ex2 times h_index(P^cycle) for each (index,cycle).
    r=len(tau)
    p=Counter({(0,)*r:1})
    for k,l in ((ex1,0),(ex2,0))+factors:
        vals=alpha(k,r)
        if not l:
            vals=[x for x in vals if max(x)<=1]
        new=Counter()
        for u,c in p.items():
            for v in vals:
                new[tuple(x+(l or 1)*y for x,y in zip(u,v))]+=c
        p=new
    out=0
    for perm in permutations(range(r)):
        w=tuple(tau[i]+perm[i]-i for i in range(r))
        sign=(-1)**sum(perm[i]>perm[j] for i in range(r) for j in range(i+1,r))
        out+=sign*p[w]
    return out


@cache
def cycles(e):
    types=[(k,l,t) for k in range(1,e+1) for l in range(1,e//k+1)
           for t in (0,1)]  # t=1 exterior
    def rec(rem,i):
        if rem==0:
            yield (),1
            return
        for j in range(i,len(types)):
            k,l,t=types[j]
            if k*l>rem:
                continue
            for tail,z in rec(rem-k*l,j):
                yield (types[j],)+tail,z*l*(1+tail.count(types[j]))*(-1)**((l-1)*t)
    return tuple(rec(e,0))


def coefficients(n,f,h,tau,limit=None):
    assert h>=len(tau)>0 and h+2<=n
    e=sum(tau)
    assert e<=h+2 and tau==tuple(sorted(tau,reverse=True))
    scale=factorial(e)
    size=n*f-h-e
    limit=min(limit if limit is not None else size//2,size//2)
    ans=[0]*(limit+1)
    H=h+2
    for r in range(e+1):
        for terms,den in cycles(e-r):
            assert scale%den==0
            j=sum(l for k,l,t in terms if t)
            v=sum(l for k,l,t in terms if not t)
            if j>H or any(k+t>f for k,l,t in terms):
                continue
            for i in range(r+1):
                for y in range(r-i+1):
                    s=r-i-y
                    kind=tuple((k,l) for k,l,t in terms)+((s,1),)
                    m=extract(tau,i,y,kind)*(-1)**r*(scale//den)
                    if not m:
                        continue
                    for l0 in range(1+min(n-H-v,f-H+j)-s):
                        g=H+s+l0-j
                        count=n-H-s-l0-v
                        if g<0:
                            continue
                        top=g*(f-g)+f*count+l0+i-y+sum(l*(f-k-t) for k,l,t in terms)
                        assert (size-top)%2==0
                        start=(size-top)//2
                        # The top of this raw monomial group decreases as
                        # l0 increases, including the change in U_l0.
                        if start>limit:
                            break
                        d=limit-start
                        p=[m*(-1)**l0]+[0]*d
                        factors=Counter({1:1}) # binary first difference
                        for u,b in [(g,f-g),(count,f),(l0,1)]:
                            a,b=sorted([u,b])
                            factors.update(range(b+1,b+a+1))
                            factors.subtract(range(1,a+1))
                        for k,l,t in terms:
                            factors[(f-k-t+1)*l]+=1
                            factors[l]-=1
                        for b in (+factors).elements():
                            for z in range(d,b-1,-1):
                                p[z]-=p[z-b]
                        for b in (-factors).elements():
                            for z in range(b,d+1):
                                p[z]+=p[z-b]
                        for z in range(max(0,start),limit+1):
                            ans[z]+=p[z-start]
    assert all(v%scale==0 for v in ans)
    ans=[v//scale for v in ans]
    assert all(v>=0 for v in ans[tau[0]+1:])
    return ans


def approx(a,h,tau,end):
    R=h+2-sum(tau)
    L=a-h-2
    lengths=[w-j+sum(row>j for row in tau[i+1:])
             for i,w in enumerate(tau) for j in range(w)]
    def row(l):
        p=[1]+[0]*end
        for j in list(range(2,R+1))+list(range(1,l+1))+lengths:
            for i in range(j,end+1):
                p[i]+=p[i-j]
        return p
    return [t-s for t,s in zip(row(L+sum(tau)),row(L))]


def check():
    ref=ind=0
    for a,b,h in [(4,6,2),(5,7,2),(5,8,3),(6,9,3),(7,11,4),(10,15,5)]:
        for e in range(1,5):
            for tau in partitions(e,h):
                if tau[0]+1>a:
                    continue
                for n,f in [(a,b),(b,a)]:
                    row=coefficients(n,f,h,tau)
                    if len(tau)==1:
                        result=binary(n,f,h,e)
                        assert all(row[m]==v for m,v in result.items())
                        ind+=len(result)
                    if a<=5 and b<=8 and e<=3:
                        tail=tuple(1+i for i in tau)+(1,)*(h-len(tau))
                        for m in range(tail[0],len(row)):
                            lam=(n*f-sum(tail)-m,m)+tail
                            assert row[m]==direct(n,f,lam),(a,b,h,tau,m)
                            ref+=1
    print("Individual multiplicities checked against the ordinary alternant",ref)
    print("Matches to the one-letter grouped formula",ind)
    for a,b,h,tau in [(16,24,8,(2,1)),(24,30,6,(2,1)),(24,32,8,(2,1)),
                      (25,28,4,(2,2)),(32,48,16,(2,2)),(36,54,20,(3,1)),
                      (50,75,25,(1,1,1)),(60,90,30,(2,1))]:
        s,t=(coefficients(n,f,h,tau) for n,f in ((a,b),(b,a)))
        delta=[y-x for x,y in zip(s,t)]
        first=next(i for i in range(tau[0]+1,len(s)) if delta[i]>0)
        start=1+comb(h+2-sum(tau),2)+sum(comb(r,2) for r in tau)
        assert first==start+a-h-1
        assert all(delta[i]>0 for i in range(first,len(s)))
        assert not any(delta[tau[0]+1:first])
        print("Full rows a b h tau",a,b,h,tau,"first strict",first,
              "last m",len(s)-1,"last gap",delta[-1])


if __name__=="__main__":
    check()
