"""Direct ranks for Section 3 by polarization, averaging and evaluation.

The target rows evaluate centered configurations over a prime field.
Full column rank certifies linear independence over the rationals.
"""
from functools import cache
from math import comb
from random import Random

P = 1_000_003


@cache
def free(n, d, h, top, least=(1, 0)):
    # Multisets of (degree, second-letter exponent).
    if not n:
        return ((),) if d == h == 0 else ()
    if not n <= d <= n*top or not 0 <= h <= d:
        return ()
    ans = []
    for b in range(least[0], min(top, d)+1):
        for t in range(min(b, h)+1):
            if (b, t) < least:
                continue
            for w in free(n-1, d-b, h-t, top, (b,t)):
                ans.append(((b,t),)+w)
    return tuple(ans)


def columns(n, d, h, allow_two=False):
    for j in range(1 if allow_two else 2, (d-n+2)//2+1):
        # Two sites of degree j receive the common form of degree 2j.
        for s in range(min(2*j,h)+1):
            for w in free(n-2,d-2*j,h-s,max(j-1,1)):
                yield tuple((comb(j,t)*comb(j,s-t),
                             tuple(sorted(((j,t),(j,s-t))+w)))
                            for t in range(max(0,s-j), min(j,s)+1))


def row(cols, n, rng):
    pts = [(rng.randrange(P), rng.randrange(P)) for _ in range(n-1)]
    pts.append(tuple(-sum(v) % P for v in zip(*pts)))

    @cache
    def monomial(k,b,t):
        x,y = pts[k-1]
        return pow(x,b-t,P)*pow(y,t,P) % P

    @cache
    def average(w):
        if not w:
            return 1
        # Keep repeated entries to count all permutations with multiplicity.
        return sum(monomial(len(w),b,t)*average(w[:i]+w[i+1:])
                   for i,(b,t) in enumerate(w)) % P
    r = [sum(c*average(w) for c,w in col) % P for col in cols]
    average.cache_clear()
    monomial.cache_clear()
    return r


def rank(cols, n, rng):
    if not cols:
        return 0
    rows = {}
    for _ in range(len(cols)+5):
        v = row(cols,n,rng)
        for j in range(len(v)):
            x = v[j]
            if x == 0:
                continue
            if j not in rows:
                inv = pow(x,-1,P)
                rows[j] = [u*inv % P for u in v]
                break
            v = [(u-x*y) % P for u,y in zip(v,rows[j])]
    return len(rows)


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rng = Random(2026121801)
    for n in range(3,8):
        checks = terms = peak = 0
        for d in range(n+2, 19):
            for h in range(d//2+1):
                cols = tuple(columns(n,d,h))
                if not cols:
                    continue
                result = rank(cols,n,rng)
                assert result == len(cols), (n,d,h,result,len(cols))
                checks += 1
                terms += len(cols)
                peak = max(peak, len(cols))
        print("sites",n,"weights",checks,"columns",terms,"largest",peak)
    cols = tuple(columns(4,4,2,True))
    bad = rank(cols,4,rng)
    assert len(cols) == 3 and bad == 1
    print("outside lemma with B=2, sites 4 weight (2,2), rank",
          bad,"of",len(cols))


if __name__ == "__main__":
    run()
