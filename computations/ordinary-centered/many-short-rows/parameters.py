"""Enumerate the numerical reductions in the adjacent argument."""
from itertools import combinations_with_replacement
from adjoint import partitions
from functools import cache


@cache
def markers(c, j, q):
    return tuple((gam, tuple(sum(x >= i for x in gam) for i in range(1, q+1)))
                 for gam in partitions(c*j, j, q-1))


def test():
    counts = [0]*7
    for a in range(3, 10):
        b = a+1
        # If T>S+c then T<=a−2 and S>=c.
        for c in range(1, (a-1)//2+1):
            q = b+c
            for t in combinations_with_replacement(range(1, q+1), a-2):
                first = a*b-q-sum(t)
                if first < q or t[0] != 1:
                    continue
                T = sum(x < b for x in t)
                S = c+sum(max(0, x-b) for x in t)
                if T <= S+c:
                    continue
                rho = tuple(q-x for x in t if x < q)
                assert len(rho) <= a-2
                e = first-q
                assert e >= a
                mu = tuple(sum(x >= i for x in rho) for i in range(1, q+1))
                assert sum(mu[:c]) == c*(a-1)-S and mu[c] == T
                assert sum(mu[:c+1]) > c*a
                counts[0] += 1
                counts[1] += int(c > 1)
                counts[2] += int(t[-1] == q)
                for j in range(1, a-1):
                    k = a-j
                    for gam, cols in markers(c, j, q):
                        if any(v > x or x > v+k-1 for x, v in zip(mu, cols)):
                            continue
                        N = k+c-gam[0]
                        assert N >= 2
                        assert k >= T-S+1 and gam[0] <= c+S
                        assert c*j-sum(cols[:c]) <= S
                        if j > 1:
                            d = c-(gam[-1] if len(gam) == j else 0)
                            assert (j-1)*k > d
                        counts[3] += 1
                        counts[4] += int(j % 2 == 0)
                        counts[5] += int(N == 2)
                        counts[6] += int(sum(x > c for x in gam) >= 2)
    print("shapes, with c>1, with ties", *counts[:3])
    print("marker labels, with even j, N=2, >=2 parts above c", *counts[3:])


if __name__ == "__main__":
    test()
