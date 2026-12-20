"""Exact matching matrix for the asymptotic argument with three pairs."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations
from math import factorial as fac
from boundary import parts


def matches(v):
    if not v:
        yield ()
        return
    for i in range(1,len(v)):
        for m in matches(v[1:i]+v[i+1:]):
            yield ((v[0],v[i]),)+m


def pattern(x,y):
    """Return block types before adding any extra singleton labels."""
    v = [{j} for j in set(t for pair in x+y for t in pair)]
    for i,j in x+y:
        a,b = (next(p for p in v if t in p) for t in (i,j))
        if a!=b:
            v.remove(b)
            a.update(b)
    sizes = []
    for g in v:
        a,b = (sum(i in g for i,j in m) for m in (x,y))
        sizes.append((len(g),a,b))
    return tuple(sorted(sizes))


def conv(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))]


@cache
def weights(g,j):
    u,a,b = g
    return [F(fac(u+k-a-1)*fac(u+k-b-1),fac(u+k-1)*fac(k)) for k in range(j+1)]


@cache
def series(v,j):
    out = [F(0)]*(j+1)
    for pi in parts(v):
        term = [1,-1]+[0]*(j-1)
        for b in pi:
            u,e,f = map(sum,zip(*b))
            term = conv(term,weights((u,max(e,f),min(e,f)),j))
        for i,t in enumerate(term):
            out[i] += (-1)**len(pi)*t
    return out


def row(pairs,cap):
    labels = tuple(range(2*pairs))
    base = tuple((i,i+1) for i in range(0,2*pairs,2))
    coeff = Counter()
    for r in range(2*pairs+1):
        for killed in combinations(labels,r):
            q = tuple(i for i in range(2*pairs+r) if i not in killed)
            for m in matches(q):
                v = pattern(base,m)
                assert sum(u-e-f for u,e,f in v)==r
                for perm in permutations(killed):
                    pi = labels+perm
                    dest = tuple(sorted(tuple(sorted((pi[i],pi[j]))) for i,j in m))
                    coeff[r,v,dest] += (-1)**r
    out = [Counter() for _ in range(cap+1)]
    for (r,v,m),w in coeff.items():
        for c in range(max(2,r),cap+1):
            out[c][m] += F(w*fac(c-r),fac(r)*fac(c))*series(v,cap)[c-r]
    return base,out


if __name__=='__main__':
    import sympy as sp
    from inversion import value
    base,rows = row(2,9)
    for c in range(2,10):
        y = rows[c]
        other = next(k for k in y if k!=base)
        assert (y[base]-y[other])*fac(c)*(-1)**c==value(c,'determinant')
        if c>=4:
            assert sum(y.values())*fac(c)*(-1)**c==value(c,'symmetric')
    print("two-pair eigenvalue checks through c=9")
    base,rows = row(3,24)
    print("c / matching count / rank / diagonal / common-edge entry / no-common-edge entry")
    allm = list(matches(tuple(range(6))))
    for c in [6,7,8,10,12,16,20,24]:
        y = rows[c]
        a = {len(set(base)&set(m)):y[m] for m in allm}
        assert all(y[m]==a[len(set(base)&set(m))] for m in allm)
        matrix = sp.Matrix([[a[len(set(m)&set(n))] for n in allm] for m in allm])
        assert matrix.det(method="domain-ge")!=0
        print(c,len(allm),matrix.rows,a[3],a[1],a[0],flush=True)
