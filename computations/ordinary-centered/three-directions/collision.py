"""Rank by minors of the actual collision test on exterior monomial wedges."""
from collections import Counter
from math import isqrt

P = 10009
assert __debug__ and all(P % i for i in range(2, isqrt(P) + 1))


def wedges(a, y, z):
    # Order the factors by increasing z and then increasing y.
    def rec(n, k, l, b, j):
        if n == 0:
            if k == l == 0:
                yield ()
            return
        for t in range(b, min(a, l//n) + 1):
            for w in range(j if t == b else 0, min(k, a-t) + 1):
                if t*n == l and n*w+n*(n-1)//2 > k:
                    break
                for T in rec(n-1, k-w, l-t, t, w+1):
                    yield ((t,w),)+T
    yield from rec(a, y, z, 0, 0)


def column(a, M):
    # Rows are indexed by the surviving exterior wedge. The high
    # monomial follows by subtracting the low weight from the total.
    out = Counter()
    def rec(i, removed, low, c):
        if i == a:
            if removed:
                out[low] += c
            return
        z,y = M[i]
        if not removed:
            rec(i+1, True, low, c*(-1)**i)
        for h,q in ((a-z-y,(z,y)), (y,(z,y-1)), (z,(z-1,y))):
            if h and q not in low:
                j = sum(w<q for w in low)
                rec(i+1, removed, low[:j]+(q,)+low[j:], c*h*(-1)**(len(low)-j))
    rec(0, False, (), 1)
    return {k:t % P for k,t in out.items() if t % P}


def minor(a,y,z):
    basis = list(wedges(a,y,z))
    # Count by an independent elementary symmetric function recurrence.
    d = Counter({(0,0,0): 1})
    for i in range(a+1):
        for j in range(a-i+1):
            d.update({(n+1,u+i,v+j):c for (n,u,v),c in d.items()
                      if n<a and u+i<=y and v+j<=z})
    assert len(basis) == d[a,y,z] > 0
    cols = [column(a,M) for M in basis]
    freq = Counter(k for C in cols for k in C)
    pivots = {}
    for C in sorted(cols, key=len):
        while C:
            k = min(C, key=lambda q:(freq[q],q))
            if k not in pivots:
                t = pow(C[k], -1, P)
                pivots[k] = {r:t*w % P for r,w in C.items()}
                break
            t = C[k]
            for r,w in pivots[k].items():
                v = (C.get(r,0)-t*w) % P
                if v:
                    C[r] = v
                else:
                    C.pop(r,None)
    print(a,(a*a-y-z,y,z),'inputs',len(basis),'rows used',len(freq),'rank',len(pivots))
    assert len(pivots) == len(basis)
    return len(basis)


if __name__ == '__main__':
    n = 0
    for a in (4,6):
        for z in range(3*a//2-4):
            n += minor(a,(a*a-z)//2,z)
    for a,y,z in [(8,28,1),(8,10,7),(8,12,7),(10,12,10)]:
        n += minor(a,y,z)
    print('total independent columns',n,'prime',P)
