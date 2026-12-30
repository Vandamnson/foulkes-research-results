"""Support floors, prime rounding, and allocations in the last theorem."""
from math import isqrt


def order(n):
    return next(p-1 for p in range(n+1, 2*n+1)
                if all(p % j for j in range(2, isqrt(p)+1)))


def ceildiv(i, j):
    return (i+j-1)//j


print("g M K0 groups A C")
for g in range(3, 25001):
    G = g+1
    M = order(G)
    assert M % 2 == 0 and G <= M <= 2*G-2
    K = 4*M+g+2
    groups = max(ceildiv(K, g-1), ceildiv(K, M)+3)
    A = M*groups
    C = A+K+4*M
    assert A-K >= 3*M and groups*(g-1) >= K
    assert C < 38*G
    if G >= 13:
        assert K <= 9*G-7 <= 10*(G-2)
        assert K <= 5*M+1 and C <= 19*M+1
    if g <= 12 or g in (100, 1000, 25000):
        print(g, M, K, groups, A, C)
    for t in (2, 3, 4, 20, 47):
        k = K+t*M
        assert t*M+4*M+1-g == k-2*g-1
        assert k-K-3*M < (t-2)*M
        if t >= 4:
            j = K+3*M-1
            assert C-j-1 >= A+M
            assert C-A-M >= 2*M
            assert A-K >= 2*M+(M-1)
    if g <= 500:
        for f in range(1, g+1):
            cost = f+f*(g-f)
            assert cost >= g
            if cost == g:
                assert f in (1, g) and min(g-1, M) < cost
print("bounds through gap 25000, per-group full-hit costs through gap 500")
