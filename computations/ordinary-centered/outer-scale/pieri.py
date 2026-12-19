"""Enumerate interlacing paths for the two mark projections and their replacements."""
from collections import Counter
from functools import cache
from itertools import product


@cache
def strips(shape,n):
    bounds = [range(shape[j],shape[j-1]+1) for j in range(1,len(shape))]
    def ways():
        for tail in product(*bounds):
            first = sum(shape)+n-sum(tail)
            if first>=shape[0]:
                yield (first,)+tail
    return tuple(ways())


def valid(a,b,n):
    return sum(a)+n==sum(b) and all(x>=y for x,y in zip(b,a)) and all(
        x>=y for x,y in zip(a,b[1:]))


def kap(a):
    return sum(x*(x-1-2*i) for i,x in enumerate(a))


def half(d):
    assert d%2==0
    return d//2


def check():
    one=two=rare=0
    max1=max2=0
    for r in (40,53):
        for v in range(2,11):
            for e in (0,1):
                for b in range(1,v//2+1):
                    orig = Counter()
                    for tau in strips((r,0,0),v):
                        if tau[1] < 2*b:
                            continue
                        for rho in strips(tau,e):
                            one+=1
                            assert valid((r+e-2*b,2*b,0),rho,v)
                            orig[rho]+=1
                    max1=max(max1,max(orig.values()))
            for u in range(2,v+1):
                # Compare the two ways to combine three sites independently.
                left=Counter()
                for x in strips((r,0,0,0),v):
                    for tau in strips(x,u):
                        left[tau]+=1
                right=Counter()
                for chi in strips((v,0,0,0),u):
                    for tau in strips(chi,r):
                        right[tau]+=1
                        for R in range(1,4):
                            if tau[2]>=3*R:
                                continue
                            j1=half(kap(chi)-kap((v,u)))
                            j2=half(kap(tau)-kap((r,)+chi))
                            # At smaller scales than the theorem, only
                            # require u >= 6R and r >= 2(v+u).
                            if u>=6*R and r>=2*(v+u):
                                assert j1*r+j2*R>=r*R**2
                                rare+=1
                assert left==right
                for b1 in range(1,u//2+1):
                    for b2 in range(1,b1+1):
                        donor=(r+1-2*b1-2*b2,2*b1,2*b2,0)
                        pre=Counter()
                        for x in strips((r,0,0,0),v):
                            for tau in strips(x,u):
                                if tau[2] < 2*b1:
                                    continue
                                for rho in strips(tau,1):
                                    t=max(x[1],rho[2])
                                    mid=(r+1+v-t-2*b2,t,2*b2,0)
                                    assert valid(donor,mid,v) and valid(mid,rho,u)
                                    pre[mid,rho]+=1
                                    two+=1
                        max2=max(max2,max(pre.values()))
    assert max1<=3 and max2<=8 and rare>0
    print("one mark paths",one,"max fiber",max1)
    print("two mark paths",two,"max fiber",max2)
    print("discarded pair spectral tests",rare)


if __name__=="__main__":
    check()
