"""Exact character dimensions for the first-width comparison."""
from math import prod,factorial
from functools import cache
from collections import Counter
from vertices import det


def shapes(w,h):
    yield ()
    if h:
        for t in range(1,w+1):
            for tail in shapes(t,h-1):
                yield (t,)+tail


def cycles(n,w):
    if not n:
        yield ()
    for i in range(1,min(w,n)+1):
        for y in cycles(n-i,i):
            yield (i,)+y


@cache
def data(n,sign):
    out=[]
    for c in cycles(n,n):
        z=prod(i**s*factorial(s) for i,s in Counter(c).items())
        h=[1,-1]+[0]*50
        for a in c:
            for j in range(a,len(h)):
                h[j]+=h[j-a]
        weight=factorial(n)//z*((-1)**(n-len(c)) if sign else 1)
        out.append((weight,h))
    return out


@cache
def I(n,rho,sign=False):
    if len(rho)>=n:
        return 0
    total=0
    for weight,h in data(n,sign):
        total+=weight*det([[h[v-i+j] if v-i+j>=0 else 0 for j in range(len(rho))]
                           for i,v in enumerate(rho)])
    q,r=divmod(total,factorial(n))
    assert not r and q>=0
    return q


def star(n,rho):
    return tuple(x for x in reversed([n-j for j in rho]+[n]*(n-1-len(rho))) if x)


def typ(n,rho):
    if len(rho)==1 or rho[1]<n:
        return "single"
    if len(rho)==2 or rho[2]<=n-2:
        return "double"
    return "outside"


def short(n,rho):
    return len(rho)>2 and rho[:3]==(n,n,n-1) and sum(t>=n-1 for t in rho[1:])+len(rho)-1<=n-3


def top(n,rho,sign=False):
    # Signed elementary-series inversion. At width n, a horizontal
    # n-strip is the entire first row. Higher terms are rectangular.
    u=0
    for i,x in enumerate(rho):
        if x!=n:
            break
        u+=(-1)**i*I(n-i-1,rho[i+1:],sign)
        if (n+int(sign))%2==0:
            break
    return u



if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    for n in range(3,11):
        tested=equal=exception=ties=0
        for tau in shapes(n,n-3):
            rho=(n,)+tau
            dual=star(n,rho)
            assert star(n,dual)==rho
            sign=n%2==1
            u=I(n,rho)
            s=I(n-1,rho)
            t=u-top(n,rho)
            assert u==I(n,dual,sign)
            assert s==top(n,dual,sign)
            assert s<=t
            if rho==(n,2) or (not sign and dual==(n,2)):
                assert s==t
                exception+=1
            tested+=1
            equal+=int(s==t)
            ties+=int(typ(n,rho)=="outside" and typ(n,dual)=="outside" and
                      not short(n,rho) and not short(n,dual))
        print("n",n,"labels",tested,"equal",equal,"strict",tested-equal,
              "previously excluded",ties,"exceptional",exception,flush=True)
        I.cache_clear()
