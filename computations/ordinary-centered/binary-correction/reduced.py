"""Compare the reduced positive formula (5) with the earlier signed correction."""
from functools import cache
from itertools import product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"binary-stability"))
from correction import correction
from orbits import partitions, perms
assert __debug__


def labels(r, u, L):
    # Entries are cost, original bidegrees, primed weights and core bias
    # after assignment. Cost-one bias includes only the original bracket.
    for j in range(u):
        yield 1, 0, 1, tuple(int(i == r+j) for i in range(r+u)), -3
    for wt in product(range(L//2+2), repeat=r+u):
        z,x = sum(wt[:r]), sum(wt[r:])
        if z+x > L//2+1:
            continue
        if L >= 2 and (z,x) == (2,0):
            yield 2, 2, 0, wt, 0
        if z <= 1 and x <= 1:
            if L >= 2:
                yield 2, 1, 1, wt, 2
            if L >= 3:
                yield 3, 1, 1, wt, -2
        for s in range(z, L//2+2):
            for t in range(x, L//2+2-s):
                if (s+t < 3 and (s,t) != (0,2)) or s > t+2:
                    continue
                first = 2*(s+t-1)
                for k in range(first,min(L,s+3*t)+1):
                    yield k, s, t, wt, 2+t-s-2*(k-first)


@cache
def graded(r, cap, L):
    counts = Counter(labels(r,len(cap)-r,L))
    f = {(0,(0,)*len(cap)): 1}
    for (k,s,t,wt,bias), mult in counts.items():
        if any(i > j for i,j in zip(wt,cap)):
            continue
        for _ in range(mult):
            new = Counter(f)
            for (cost, small), v in f.items():
                while cost+k <= L:
                    small = tuple(a+b for a,b in zip(small,wt))
                    if any(a > b for a,b in zip(small,cap)):
                        break
                    cost += k
                    new[cost,small] += v
            f = dict(new)
    return tuple(f.get((n,cap),0) for n in range(L+1))


def reduced(e, L, a, b):
    answer = 0
    for p,sp in perms(len(a)):
        for q,sq in perms(len(b)):
            wt = tuple(i+j for i,j in zip(a+b,p+q))
            if min(wt,default=0) < 0:
                continue
            f = graded(len(a),wt,L)
            answer += sp*sq*sum(f[k] for i in range(e+1) for k in range(L-i,-1,-2))
    return answer


if __name__ == "__main__":
    for L in (0,2,4,6):
        v = 2*L+11
        trials = nonzero = biggest = 0
        for e in (0,1,2):
            h = v+e-2
            tails = [(a,b) for s in range(min(L,3)+1) for t in range(min(L-s,3)+1)
                     for a in partitions(s,2) for b in partitions(t,2) if len(a)+len(b) <= 2]
            for a,b in tails:
                sigma = (h-sum(a),)+a
                theta = (v-sum(b),)+b
                expected = correction(sigma,theta,L)
                got = reduced(e,L,a,b)
                assert got == expected >= 0, (L,e,a,b,got,expected)
                trials += 1
                nonzero += bool(got)
                biggest = max(biggest,got)
        print(f"L={L} comparisons={trials} positive={nonzero} largest={biggest}")
    print("Single rows, e=0")
    print([(L,reduced(0,L,(),())) for L in range(0,22,2)])
    print("Growing tails, e=0")
    for r in range(1,7):
        m = r//2
        loss = reduced(0,2*r,(2,)*m,())
        assert loss >= r-m+1
        print(f"r={r} m={m} lower={r-m+1} loss={loss}")
