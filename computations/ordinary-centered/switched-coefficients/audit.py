"""Audit the determinant evaluation, ordered coefficients and Pieri certificates."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import factorial,prod
from pathlib import Path
from square import TABLES,high,transfer,exps,K
from branches import get
assert __debug__

# Direct determinants at a tuple, avoiding encoded products and transfers.
points=((1,2,-3,0,2),(4,0,3,1,-4),(-1,1,2,2,-1),(3,1,-4,1,2),(1,1,2,0,3))


@cache
def minor(L):
    if not L:
        return 1
    return sum((-1)**(len(L)-1-i)*points[v][len(L)-1]*minor(L[:i]+L[i+1:])
               for i,v in enumerate(L))


def direct(tab):
    blocks=[tuple(map(int,t)) for t in tab.split()]
    total=0
    for p in permutations(range(5)):
        # Substitute v_i + t_i v_0. At most one t per determinant.
        d={0:1}
        for I in blocks:
            A=tuple(p[j] for j in I)
            factors=[(0,minor(A))]
            if 0 not in I:
                factors+=[(1<<i,minor(tuple(p[j] if j!=i else p[0] for j in I))) for i in I]
            z=Counter()
            for k,t in d.items():
                for s,x in factors:
                    if not s&k:
                        z[s|k]+=x*t
            d=z
        total+=d.get(30,0)
    return total


def check_columns():
    @cache
    def mono(i,n):
        return prod(x**j for x,j in zip(points[i],exps(n)))
    @cache
    def value(M):
        if not M:
            return 1
        return sum(mono(len(M)-1,n)*value(M[:j]+M[j+1:]) for j,n in enumerate(M))
    n=0
    for mu,tabs in TABLES.items():
        for t in tabs:
            c=transfer(high(mu,t))
            test=direct(t)
            assert test and test==sum(value(M)*w for M,w in c.items())
            n+=1
    print("raw determinant evaluations",n,flush=True)


prime=10009
assert all(prime%d for d in range(2,101))


@cache
def digits(n):
    x=tuple((n>>(3*i))&7 for i in range(5))
    assert sum(x)==5
    return x


@cache
def fac(n):
    return prod(factorial(x) for x in digits(n))


def check_one(mu,P,lam,alpha,N,answer):
    # Every coefficient is now multiplied by all six monomial factorials.
    # Work on tensors with letters in labeled positions, then use symmetry.
    assert tuple(x-y for x,y in zip(lam,mu))==alpha and digits(N[0])==alpha
    assert tuple(map(sum,zip(*(digits(n) for n in N))))==lam
    @cache
    def factor(u):
        t=tuple(v-w for v,w in zip(lam,digits(u)))
        if t==mu:
            return -1
        if min(t)<0 or any(sum(sorted(t,reverse=True)[:j])>sum(mu[:j]) for j in range(1,5)):
            return 0
        # Difference of squared norms after adding rho.
        den=sum((x+4-j)**2-(y+4-j)**2 for j,(x,y) in enumerate(zip(mu,t)))
        assert den>0
        return -2*pow(den,-1,prime)%prime
    @cache
    def tensor(u,M):
        f=factor(u)
        if f==-1:
            return P.get(M,0)*fac(u)*prod(map(fac,M))%prime
        if not f:
            return 0
        out=0
        for i,b in enumerate(digits(u)):
            if not b:
                continue
            for j in range(i+1,5):
                diff=8**j-8**i
                if not factor(u+diff):
                    continue
                for k,v in enumerate(M):
                    t=digits(v)[j]
                    if t:
                        R=tuple(sorted(M[:k]+(v-diff,)+M[k+1:]))
                        out+=b*t*tensor(u+diff,R)
        return out*f%prime
    actual=sum(tensor(u,tuple(sorted(N[:i]+N[i+1:]))) for i,u in enumerate(N))
    expected=answer.numerator*pow(answer.denominator,-1,prime)*prod(map(fac,N))
    assert expected%prime and (actual-expected)%prime==0
    tensor.cache_clear()


def witnesses():
    lines=Path(__file__).with_name("branches.txt").read_text().splitlines()
    count=Counter()
    for line in lines:
        if line.startswith("square type"):
            mu=literal_eval(line.split("square type ")[1].split(" nonzero")[0])
            assert mu in (K[0],K[-1])
            P=get(mu)
            continue
        if not line.startswith("("):
            continue
        t,rest=line.split(" alpha ")
        a,rest=rest.split(" certificate ")
        w,f=rest.split(" coordinates ")[0].rsplit(" ",1)
        check_one(mu,P,literal_eval(t),literal_eval(a),literal_eval(w),Fraction(f))
        count[mu]+=1
    assert count=={K[0]:46,K[-1]:67}
    print("labeled tensor checks modulo",prime,"by shape",dict(count))


if __name__=="__main__":
    check_columns()
    witnesses()
