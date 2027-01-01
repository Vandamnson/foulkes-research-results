"""Reconstruct the binary character with one transverse y by slot choices.
No prior legality cutoff in B. All polynomial calculations use integers.
"""
from collections import Counter
from functools import cache
from hook_mixed import weights, plus, times, G, shift

assert __debug__


@cache
def slots(n, c):
    # Ordinary slots carry weights 1..q^c and can repeat.
    # x slots carry weights 1..q^(c-1) and cannot repeat.
    # First select i different x slots by a descending update.
    pure = [(1,)] + [()] * n
    for j in range(c + 1):
        for k in range(1, n + 1):
            pure[k] = plus(pure[k], shift(pure[k-1], j))
    marked = [(1,)] + [()] * n
    for j in range(c):
        for k in range(n, 0, -1):
            marked[k] = plus(marked[k], shift(marked[k-1], j))
    return tuple(times(pure[n-i], marked[i]) for i in range(n+1))


def get(p, k):
    return p[k] if 0 <= k < len(p) else ()


def ycoeff(n, c, k):
    v = slots(n-1, c)
    return plus(times((1,)*c, get(v, k)), times((1,)*(c-1), get(v, k-1)))


def run(N):
    counts = Counter()
    for b in range(2, N+1):
        for a in range(1, b):
            p = list(slots(b,a))
            while not p[-1]:
                p.pop()
            assert tuple(p) == slots(a,b)
            prev = prev2 = ()
            for k in range(b+3):
                raw = plus(ycoeff(b,a,k), ycoeff(a,b,k), -1)
                # Multiply the recurrence by q before division by
                # (1+x)(1+x/q). The pure x coefficients have cancelled.
                h = plus(plus(shift(raw,1), times((1,1),prev),-1),prev2,-1)
                assert not h or not h[0]
                p = h[1:]
                assert p == (weights(a,b,k) if k else ()), (a,b,k)
                if k == a-1 and k:
                    assert p == shift(times((1,)*k, G(a,b-a-1)),a+k*(k-1)//2)
                    counts["last nonzero"] += 1
                if k >= a:
                    assert not p
                    counts["beyond support"] += 1
                if k == a+1 and a >= 2:
                    assert shift(raw, 1) == prev2
                    counts["last numerator"] += 1
                counts["full polynomials"] += 1
                prev2, prev = prev, p
    print("Binary slot products and cross division through b =",N)
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    run(20)
