"""Independent local checks of skew equations, bracket orders and anchor pairing."""
from fractions import Fraction
from functools import cache
from itertools import combinations
from random import Random

assert __debug__
rng = Random(315347)


def skew(n):
    def kernel(entries):
        @cache
        def pf(J):
            if not J:
                return 1
            return sum((-1)**(i+1)*entries.get((J[0], J[i]), 0)
                       *pf(J[1:i]+J[i+1:]) for i in range(1, len(J)))
        p = [(-1)**i*pf(tuple(j for j in range(n) if i != j)) for i in range(n)]
        for i in range(n):
            assert not sum((entries.get((i, j), 0)-entries.get((j, i), 0))*p[j]
                           for j in range(n))
        return p

    base = {(i, i+1): 1 for i in range(0, n-1, 2)}
    p = kernel(base)
    assert p == [0]*(n-1)+[1]
    for i in range(n-1):
        q = kernel({**base, (i, n-1): 1})
        assert abs(q[i ^ 1]) == q[-1] == 1 and sum(map(abs, q)) == 2
    for _ in range(10):
        kernel({pair: rng.randrange(-3, 4) for pair in combinations(range(n), 2)})
    print('skew size', n, 'independent derivatives modulo line', n-1)


def bracket_ranges():
    counts = [0]*5
    for a in range(6, 151, 2):
        for s in range(3, a//2+1):
            for B in range(2, a+2):
                L = a-B
                if L < s and B < 12:
                    assert 6 <= a <= 2*B-2 and s+1 <= B <= 11
                    counts[0] += 1
                    continue
                if L >= s and B <= 11:
                    if a <= 20:
                        counts[1] += 1
                        continue
                    if B <= 6:
                        C = a-B
                        assert a-7 > s and a-1 <= 2*(C-1) and s+1 < C and 2*B <= a-4
                        counts[2] += 1
                        continue

                b = [(B-6+i)//3 for i in range(3)]
                b[2] += 2
                exposure = [b[0]+2, b[1]+2, b[2]]
                assert sum(b) == B-4 and min(b) >= 0 and b[2] > 0
                assert max(exposure) == (B+2)//3 and min(exposure) == B//3
                assert a-s >= 4 and a-s+B >= 4
                M = 2*(B-6)//3 if B >= 12 else B-3
                assert 2 <= M <= B-3 and 3*M+1 >= B
                slots, rem = divmod(a+s+1, s)
                assert slots*min(M, s)+min(rem, M) >= B
                N = a-max(exposure)
                if B >= 12:
                    assert N >= max(7, s) and N-2 < 2*(N-3)
                    assert min(B-4-b[i]+2+2*(i == 2)-M for i in range(3)) >= 4
                    counts[3] += 1
                else:
                    assert N >= s+7
                    counts[4] += 1
    print('parameter triples by branch', *counts)


def trace_pairing():
    checked = 0
    for n in range(12, 31):
        x = [rng.randrange(1, 12) for _ in range(n-1)]
        x += [-sum(x)]
        w = [Fraction(i) for i in range(n-1)]
        w += [(1-sum(a*b for a, b in zip(w, x)))/x[-1]]
        Q = [[Fraction(i == j, x[i])-w[i]-w[j] for j in range(n)] for i in range(n)]
        assert all(sum(a*b for a, b in zip(row, x)) == 0 for row in Q)
        for i in range(n):
            for j, k in combinations([t for t in range(n) if t != i], 2):
                assert x[i]*(Q[j][k]-Q[j][i]-Q[i][k]+Q[i][i]) == 1
                checked += 1
    print('trace pairings', checked)


for n in range(3, 14, 2):
    skew(n)
bracket_ranges()
trace_pairing()
