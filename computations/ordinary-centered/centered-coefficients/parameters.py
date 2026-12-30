"""Numerical tests of the inequalities in Sections 2, 6, 7 and 8."""
from itertools import combinations_with_replacement
from functools import cache
from mixed import partitions


@cache
def markers(H, j, D, q):
    return tuple((gam, tuple(sum(x >= i for x in gam) for i in range(1, q+1)))
                 for gam in partitions(H*j-D, j, q-1))


def test():
    counts = [0]*9
    for a in range(4, 9):
        for H in range(1, a-2):
            q = a+H+1
            for t in combinations_with_replacement(range(1, q+1), a-2):
                T = sum(x < a+1 for x in t)
                S = H+sum(max(0, x-a-1) for x in t)
                if T <= S:
                    continue
                L = max(0, H+S-T)
                rho = tuple(q-x for x in t if x < q)
                assert len(rho) <= a-2
                mu = tuple(sum(x >= i for x in rho) for i in range(1, q+1))
                assert sum(mu[:H]) == H*(a-1)-S and mu[H] == T
                assert sum(mu[:H+1]) == H*a+T-S-H
                for g in range(1, H+1):
                    h = q-a-g
                    e = a*(a+g)-2*q-sum(t)
                    if e < 0:
                        continue
                    counts[0] += 1
                    assert sum(rho) == a*h+e
                    if e < a*g+L:
                        assert 2*t[1] > a-2*L
                        if t[0] == 1:
                            assert t[1] > a-1-2*L and T <= S+H
                            if T == S+H:
                                assert e == a*g-1 and all(x >= a for x in t[1:])
                        counts[1] += 1
                        continue
                    counts[2] += 1
                    counts[3] += int(g > 1)
                    counts[4] += int(t[-1] == q)
                    for j in range(1, a-1):
                        k = a-j
                        for D in range(min(j*(g-1), S+1)+1):
                            for gam, cols in markers(H, j, D, q):
                                if any(v > x or x > v+k-1 for x, v in zip(mu, cols)):
                                    continue
                                R = j+D
                                ell = q-R
                                assert e-a*g+R > L
                                assert H*j-D-sum(cols[:H]) <= S-D
                                assert k >= T-cols[H]+1
                                assert k-D >= T-S+1
                                assert ell-gam[0]-1 >= T-S
                                for p in range(k):
                                    deg = H*j-D+(H+1)*p
                                    assert deg-(k-D)+(H+1)*(k-p) == H*a
                                    assert deg+(H+1)*(k-p)-sum(mu[:H+1]) == k-D+H+S-T
                                counts[5] += 1
                                counts[6] += int(D > 0)
                                counts[7] += int(ell-gam[0] == 2)
                                counts[8] += int(k-D == 2)
    print("shapes, outside (1), inside (1), inside with g>1, inside with ties", *counts[:5])
    print("marker labels, D>0, N=1, l-s=2", *counts[5:])


if __name__ == "__main__":
    test()
