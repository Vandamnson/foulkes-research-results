"""Exact highest-weight test for polynomials on a line with labelled marks."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement as multisets, combinations, product, permutations
from math import gcd, comb


def monomials(n, c, alpha, wedge=False):
    m = sum(alpha)
    choose = combinations if wedge else multisets
    width = c+m+(n-1 if wedge else 0)
    for red in product(*(multisets(range(n-2), k) for k in alpha)):
        zeros = sum(v.count(0) for v in red)
        for black in choose(range(width+1), n):
            if black[0]+black[1] >= zeros + int(wedge):
                yield (black,)+red


def lower(x, wedge=False):
    for block, v in enumerate(x):
        alternating = wedge and block == 0
        for i, d in enumerate(v):
            if not d or (i and v[i-1] >= d-int(alternating)):
                continue
            w = v[:i]+(d-1,)+v[i+1:]
            yield x[:block]+(w,)+x[block+1:], d*(1 if alternating else v.count(d))


def rank(columns):
    # Primitive integer column elimination with arbitrary precision. Never
    # rescale a column by zero. The list of candidate rows is unrestricted.
    pivots = {}
    for v in sorted(columns, key=len):
        v = v.copy()
        while v:
            i = max(v)
            if i not in pivots:
                pivots[i] = v
                break
            w = pivots[i]
            a, b = v[i], w[i]
            common = gcd(a,b)
            a, b = a//common, b//common
            v = {j:b*h for j,h in v.items()}
            for j,h in w.items():
                k = v.get(j,0)-a*h
                if k:
                    v[j]=k
                elif j in v:
                    del v[j]
            if v:
                g = gcd(*v.values())
                if g > 1:
                    v = {j:h//g for j,h in v.items()}
    return len(pivots)


def structural_rank(columns):
    # An augmenting path for each column, using a breadth-first search.
    hits = {}
    for start in range(len(columns)):
        via = {start:None}
        queue = [start]
        for v in queue:
            for i in columns[v]:
                w = hits.get(i)
                if w is None:
                    hits[i]=v
                    while via[v]:
                        v,i=via[v]
                        hits[i]=v
                    break
                if w not in via:
                    via[w]=(v,i)
                    queue.append(w)
            else:
                continue
            break
    return len(hits)


def matrices(n, c, alpha, wedge=False):
    m = sum(alpha)
    extra = m*(n-1)+(comb(n,2) if wedge else 0)
    grades = defaultdict(list)
    for x in monomials(n,c,alpha,wedge):
        b = sum(map(sum,x))-extra
        if 2*b<=n*c-m:
            grades[b].append(x)
    for b, xs in sorted(grades.items()):
        ids = {}
        cols = []
        for x in xs:
            cols.append({ids.setdefault(y,len(ids)):d for y,d in lower(x,wedge)})
        yield b, xs, cols, ids


@lru_cache(None)
def counts(n,c,alpha,wedge=False):
    result=Counter()
    for b,xs,cols,ids in matrices(n,c,alpha,wedge):
        nullity = len(xs)-rank(cols)
        if nullity:
            assert b>=0
            result[b]=nullity
    return result


def sign(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])


def schur(n,c,nu,wedge=False):
    """Return multiplicities keyed by second part for this fixed tail."""
    totals=Counter()
    for p in permutations(range(len(nu))):
        alpha=[v+p[i]-i for i,v in enumerate(nu)]
        if min(alpha,default=0)<0:
            continue
        key=tuple(sorted(filter(bool,alpha), reverse=True))
        for b,h in counts(n,c,key,wedge).items():
            totals[b]+=sign(p)*h
    assert all(h>=0 and (not h or b>=max(nu,default=0)) for b,h in totals.items())
    return +totals
