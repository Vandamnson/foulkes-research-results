"""Exact tests of the determinant shift, exterior quadratics, and centering."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'second-width'))
from monomials import compositions, sign


def weights(n, degrees, odd):
    zero = (0,)*n
    m = Counter({zero:1})
    for j,r in Counter(degrees).items():
        types = list(compositions(j,n))
        choices = combinations if odd else combinations_with_replacement
        site = Counter(tuple(map(sum,zip(*items))) for items in choices(types,r))
        m = multiply(m,site)
    return m


def multiply(x,y):
    ans = Counter()
    for a,m in x.items():
        for b,n in y.items():
            ans[tuple(i+j for i,j in zip(a,b))] += m*n
    return ans


def mult(w,lam):
    return sum(sign(pi)*w[tuple(t+h-i for i,(t,h) in enumerate(zip(lam,pi)))]
               for pi in permutations(range(len(lam))))


def shifts():
    checks = copies = 0
    # Work in n letters, where multiplication by det gives a shifted product.
    # Check inequality, since the new factor need not be divisible by det.
    for n in [2,3,4]:
        for odd in [False,True]:
            for choice in combinations_with_replacement(range(1,4),n):
                before = weights(n,choice,not odd)
                after = weights(n,[x+1 for x in choice],odd)
                for extra in [(),(1,)]:
                    other = weights(n,extra,odd)
                    A = multiply(before,other)
                    B = multiply(after,other)
                    for lam in A:
                        if tuple(sorted(lam,reverse=True)) != lam:
                            continue
                        m = mult(A,lam)
                        v = mult(B,tuple(t+1 for t in lam))
                        assert 0<=m<=v
                        checks += 1
                        copies += m
    print("Determinant shift labels",checks,"initial copies",copies)


def quadratic():
    count = 0
    for h in range(2,7):
        for j in range(2,h+1):
            edges = [(0,i) for i in range(h)]+[(1,i) for i in range(1,j)]
            assert len(set(edges))==h+j-1
            assert all(tuple(sorted((q,t))) in edges for x,y in edges
                       for s,t in [(x,y),(y,x)] for q in range(s))
            mu = (h+1,j+1)+(2,)*(j-2)+(1,)*(h-j)
            assert tuple(Counter(x for e in edges for x in e)[i] for i in range(h)) == mu
            if h<=5:
                assert mult(weights(h,[2]*(h+j-1),True),mu)==1
            count += 1
    print("Exterior quadratic labels",count)


def rank(rows):
    # A full rank modulo this prime also gives full rank in characteristic zero.
    p = 1000003
    pivots = {}
    for v in rows:
        v = {k:x%p for k,x in v.items() if x%p}
        while v:
            k = min(v)
            if k not in pivots:
                scale = pow(v[k],-1,p)
                pivots[k] = {i:(t*scale)%p for i,t in v.items()}
                break
            c = v[k]
            for i,t in pivots[k].items():
                a = (v.get(i,0)-c*t)%p
                if a:
                    v[i] = a
                elif i in v:
                    del v[i]
    return len(pivots)


def triples():
    cases = columns = 0
    for degree in range(1,13):
        for odd in (False,True):
            choices = combinations if odd else combinations_with_replacement
            basis = list(choices(range(degree+1),3))
            def image(I):
                # Independent sites (x,y),(z,w),(-x-z,-y-w).
                out = Counter()
                for pi in permutations(range(3)):
                    i,j,k = [I[a] for a in pi]
                    for h in range(k+1):
                        for t in range(degree-k+1):
                            exp = (i+h,degree-i+t,j+k-h,2*degree-j-k-t)
                            out[exp] += ((-1)**degree * (sign(pi) if odd else 1) *
                                         comb(k,h)*comb(degree-k,t))
                return out
            assert rank(image(I) for I in basis) == len(basis)
            cases += 1
            columns += len(basis)
    print("Binary centered triples",cases,"independent columns",columns)


if __name__=="__main__":
    assert __debug__
    shifts()
    quadratic()
    triples()

