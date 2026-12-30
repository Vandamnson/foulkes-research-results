"""Parameter, plateau, occupancy and allocation checks for the two tests."""
from math import isqrt


def ceil(i, j):
    return (i+j-1)//j


def prime_order(n):
    return next(t-1 for t in range(n+1, 2*n)
                if all(t % j for j in range(2, isqrt(t)+1)))


def check(g, m, M, R, A):
    G = g+1
    Q = 6 if g == 3 else M
    B = 3*Q+G
    B2 = G*(Q+1)
    H = 2*M*ceil(B, 2*M)
    S = R+4*M+g+2
    J = M*ceil(g*m*G, M)
    P0 = (m+5)*M
    step = M*ceil((B+1)*J+S+m*g+3*g+4, M)
    T = P0+m*step-3*g-2
    smax = 2*m*T
    L = M*ceil(2*m, M)
    N = 4*g*(3*g+M)
    threshold = 2*N+A+B2+L+4*M
    K = A+B2+M*ceil(smax*threshold-A-B2, M)
    assert K-M < smax*threshold <= K and (K-A-B2) % M == 0
    assert (K+100*G+3)//3-g-2 > 2*(g+2)
    assert A >= max(3*g, 2*g+2) and L >= 2*m
    assert H+B <= S and M > g
    assert 4*g*(3*g+M-1) < N
    for i in {0, m-1}:
        P = P0+i*step
        t1 = P+step-3*g-2
        assert t1 <= T and t1 >= P+(B+1)*J+S+m*g+2
        assert P//M > m and P-3*g-2 > 0
        for v in {0, 1, B}:
            extra = P+v*J
            for p in {0, m-1}:
                h = p*G
                assert g*h <= J
                a = 1+t1+2*p
                assert a >= 1+extra+g*h+S+2+p*(g+2)
                for k, active_old in [(H+B, H+B-1), (S, S+1)]:
                    D = a+g-k-extra-p
                    empty_and_center = a-extra-active_old-p*(g+2)
                    assert empty_and_center >= 1
                    assert empty_and_center+int(k == S)*2 == D-g+1-h
                    assert k+extra+p < a+g
    assert threshold-2*N-(A-2*g) >= B2+L+2*M
    assert 3*g+M-2*g-g >= M and 4*g-1 >= 2*g
    return T, smax, K+100*G+3


if __name__ == "__main__":
    count = 0
    print("g m T support_bound row_threshold")
    for g in range(3, 5001):
        M = prime_order(g+1)
        B = 3*(6 if g == 3 else M)+g+1
        R = prime_order(2*B-2)
        A = prime_order(3*g)
        for m in (1, 2, g, 10*g, g*g, 10**20+g):
            out = check(g, m, M, R, A)
            count += 1
            if m == g and g in (3, 4, 5, 10, 50, 100, 500, 5000):
                print(g, m, *out)
    print("parameter pairs", count)
