"""Integer comparisons by ordinary weights, with a second full-column calculation."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from math import comb
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import partitions, normal, orbits


@cache
def signs(d):
    return [(tuple(x-i for i, x in enumerate(p)),
             (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:]))
            for p in permutations(range(d))]


def original(n, f, tail):
    # The reference does not remove the full columns before weight counting.
    total = 0
    for shift, sign in signs(len(tail)+1):
        v = tuple(x+y for x, y in zip(tail, shift[1:]))
        if min(v) >= 0 and sum(v) <= n*f:
            total += sign*sum(orbits(normal(v), 1, f)[:n+1])
    assert total >= 0
    return total


@cache
def power(n, k, d, alternating):
    # Weights of F_n U_k.
    zero = (0,)*d
    current = [Counter() for _ in range(n+1)]
    current[0][zero] = 1
    for u in product(range(k+1), repeat=d):
        if sum(u) > k:
            continue
        for count in (range(n, 0, -1) if alternating else range(1, n+1)):
            for w, value in current[count-1].items():
                current[count][tuple(x+y for x, y in zip(w, u))] += value
    return current[n]


@cache
def centered(n, k, d, odd):
    data = power(n, k, d, odd).copy()
    for i in range(d):
        temp = data.copy()
        for w, v in data.items():
            temp[w[:i]+(w[i]+1,)+w[i+1:]] -= v
        data = temp
    return data


def coefficient(data, rho, marks=None):
    total = 0
    if marks is None:
        marks = {(0,)*len(rho): 1}
    for delta, sig in signs(len(rho)):
        t = tuple(x+y for x, y in zip(rho, delta))
        total += sig*sum(v*data[tuple(x-y for x, y in zip(t, k))]
                         for k, v in marks.items())
    return total


def first_column(a, g, rho):
    # Full column formula from transposing the deficit and taking one letter.
    d = len(rho)
    count = 0
    for l in range(g+1):
        data = centered(a+l, a-1, d, True)
        for u in power(1, l, d, False):
            count += (-1)**l*coefficient(data, tuple(x-y for x, y in zip(rho, u)),
                                         power(g-l, a, d, False))
    return count


def minimum(n, d, odd):
    total = i = 0
    while n and odd:
        k = min(n, comb(i+d-1, d-1))
        total += k*i
        n -= k
        i += 1
    return total


def verify(a, g, c, d, m, limit, direct):
    b, D, L, odd = a+g, a-c, a-c-m*g, c % 2
    assert comb(m+d, d) <= a
    Q = (m+1)*(D+1)-g*comb(m+1, 2)
    E = minimum(a-m-1, d, odd)
    counts = Counter()
    marks = power(g, m, d, False)
    extra = marks.copy()
    del extra[(0,)*d]
    for N in range(limit+1):
        for s in partitions(N, d):
            rho = s+(0,)*(d-len(s))
            if N+rho[0] > a*D:
                continue
            if direct:
                tail = tuple(c+x for x in rho)+(c,)*(a-1-d)
                S = original(a, b, tail)
                T = original(b, a, tail)
                if c == 1:
                    assert T == first_column(a, g, rho)
            else:
                assert c == 1
                S = coefficient(centered(a, b-1, d, True), rho)
                T = first_column(a, g, rho)
            assert S == coefficient(centered(a, D+g, d, odd), rho)
            rhs = coefficient(centered(a, D, d, odd), rho, marks)
            assert T >= rhs >= 0, (a, b, c, m, rho, S, T, rhs)
            counts["target bounds"] += 1
            counts["positive target bounds"] += rhs > 0
            if L < m-1 or N+rho[0] > a*L or min(sum(rho[:m+1]), N-E) >= Q:
                continue
            gain = coefficient(centered(a, D-g, d, odd), rho, extra)
            assert T >= rhs >= S+gain >= S >= 0, (a, b, c, m, rho, S, T, rhs, gain)
            counts["gap bounds"] += 1
            counts["strict gap bounds"] += gain > 0
            counts["strict with positive source"] += gain > 0 and S > 0
            counts["source needs transfer"] += S > coefficient(centered(a, D, d, odd), rho)
    return counts


def report(name, counts):
    print(name)
    for k in sorted(counts):
        print(k, counts[k])


if __name__ == "__main__":
    small = Counter()
    for a in range(3, 7):
        for c, g, d, m in product((1, 2, 3), (1, 2), (1, 2, 3), (1, 2, 3)):
            if c < a and comb(m+d, d) <= a:
                small += verify(a, g, c, d, m, min(10, 16-c*(a-1)), True)
    report("ordinary multiset weights", small)
    more = Counter()
    for a, g, d, m, top in ((8, 1, 2, 2, 24), (9, 1, 2, 2, 31),
                             (10, 2, 2, 2, 32), (10, 1, 2, 3, 46),
                             (6, 2, 2, 2, 18), (7, 1, 2, 2, 21)):
        more += verify(a, g, 1, d, m, top, False)
    report("full-column calculation", more)
    assert small["strict gap bounds"] and more["source needs transfer"]
