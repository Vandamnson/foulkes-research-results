"""Exact weight-block ranks of exterior insertion and Schur bounds on their kernels."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd


@lru_cache(None)
def basis(q, s, j, odd):
    symbols = tuple(combinations(range(q), s))
    choose = combinations if odd else combinations_with_replacement
    return tuple((row, tuple(sum(i in e for e in row) for i in range(q)))
                 for row in choose(symbols, j))


def act(f, odd, z):
    """The left odd product rule, with all markers before the full symbols."""
    us, xs = f
    for i, u in enumerate(us):
        if z in u:
            continue
        x = tuple(sorted((z, *u)))
        if not odd and x in xs:
            continue
        flips = sum(y < z for y in u)
        flips += i if odd else sum(y < x for y in xs)
        yield (us[:i] + us[i+1:], tuple(sorted((*xs, x)))), (-1)**flips


def step(col, q, odd):
    out = Counter()
    for (zs, f), c in col.items():
        for z in range(zs[-1]+1 if zs else 0, q):
            for image, k in act(f, odd, z):
                out[zs + (z,), image] += c*k
    return {i: c for i, c in out.items() if c}


def rank(cols):
    """Fraction-free elimination, using a fixed order on the target basis."""
    pivots = {}
    for orig in cols:
        col = orig.copy()
        while col:
            i = min(col)
            if i not in pivots:
                pivots[i] = col
                break
            other = pivots[i]
            a, b = other[i], col[i]
            col = {k: a*col.get(k, 0)-b*other.get(k, 0) for k in col.keys() | other.keys()}
            div = gcd(*col.values())
            col = {k: c//div for k, c in col.items() if c}
    return len(pivots)


@lru_cache(None)
def alternant(q):
    return tuple((tuple(p[i]-i for i in range(q)),
                  (-1)**sum(i>j for i,j in combinations(p,2)))
                 for p in permutations(range(q)))


def schur(char, alpha):
    total = 0
    for diff, sign in alternant(len(alpha)):
        weight = tuple(x+y for x,y in zip(alpha,diff))
        if min(weight) >= 0:
            total += sign*char.get(tuple(sorted(weight, reverse=True)), 0)
    return total


@lru_cache(None)
def weights(q, s, count, odd):
    return Counter(w for _, w in basis(q, s, count, odd))


@lru_cache(None)
def schur_bound(q, s, n, odd, r, v):
    char = Counter()
    for a, ca in weights(q-1, s-2, v, odd).items():
        for b, cb in weights(q-1, s, n-v, not odd).items():
            for w in weights(q-1, q-r, 1, False):
                wt = tuple(x+y+z for x,y,z in zip(a,b,w))
                if all(x>=y for x,y in zip(wt,wt[1:])):
                    char[wt] += ca*cb
    return char


def bound(alpha, q, s, n, j, odd, r):
    m = j-r
    ans = 0
    for v in range(m+1, n+1):
        k = q-v+m  # zero-based index
        if alpha[k] != v:
            continue
        eta = tuple(x+1 for x in alpha[:k]) + alpha[k+1:]
        term = schur(schur_bound(q,s,n,odd,r,v), eta)
        assert term >= 0
        ans += term
    return ans


def test(q, s, n, j, odd, stats):
    p = n-j
    blocks = defaultdict(list)
    for u, a in basis(q,s-1,j,odd):
        for x, b in basis(q,s,p,not odd):
            w = tuple(i+k for i,k in zip(a,b))
            if all(i>=k for i,k in zip(w,w[1:])):
                blocks[w].append({((),(u,x)): 1})
    for r in range(1,j+1):
        ker = {}
        stats['maps'] += 1
        for w, cols in blocks.items():
            stats['blocks'] += 1
            stats['columns'] += len(cols)
            blocks[w] = [step(c,q,odd) for c in cols]
            nullity = len(cols)-rank(blocks[w])
            if r <= j-s*n//(q+1) or (r == 1 and p<=q-s and j*(q+1)>s*n):
                assert not nullity, (q,s,n,j,odd,r,w)
                stats['predicted injective blocks'] += 1
            if nullity:
                ker[w] = nullity
        for alpha in ker:
            m = schur(ker,alpha)
            assert m >= 0
            if not m:
                continue
            stats['kernel types'] += 1
            if s>=2:
                lim = bound(alpha,q,s,n,j,odd,r)
                assert m <= lim, (q,s,n,j,odd,r,alpha,m,lim)
                stats['bound exact on kernel types'] += int(lim==m)
                if n <= q-s:
                    assert any(alpha[q-1-i]==i+j-r+1 for i in range(s-j+r-1))
    return stats


def main():
    total = Counter()
    for q in range(1,7):
        stats = Counter()
        for s in range(1,q+1):
            for n in range(1,(q if q<=5 else 3)+1):
                for j in range(1,n+1):
                    for odd in (False, True):
                        test(q,s,n,j,odd,stats)
        print('q', q, dict(sorted(stats.items())))
        total.update(stats)
    print('All ranks over the rationals:',dict(sorted(total.items())))
    assert 0 < total['bound exact on kernel types'] <= total['kernel types']


if __name__ == '__main__':
    main()
