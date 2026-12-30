"""Check (8)-(11), support and allocation bounds, and exact prime rounding."""
from bisect import bisect_right
from math import isqrt

limit = 50000
end = 36*(limit+2)
flag = bytearray([1])*(end+1)
for i in range(2, isqrt(end)+1):
    if flag[i]:
        flag[i*i::i] = bytes(1+(end-i*i)//i)
primes = [i for i in range(2, end+1) if flag[i]]


def next_order(n):
    return primes[bisect_right(primes, n)]-1


def check(g, M, R):
    G = g+1
    Q = 6 if g == 3 else M
    B = 3*Q+G
    C = 2*Q+G-1
    H = 2*M*((B+2*M-1)//(2*M))
    S = R+4*M+g+2
    K = B+M*((max(S, 16*M+16)-B+M-1)//M)
    bound = K+2*M+B+1
    assert G <= M < 2*G and 2*B-2 <= R < 4*B-4
    assert (K-B) % M == 0 and K-M < max(S, 16*M+16) <= K
    assert min(H//2, B-C+1, (B-Q)//2, 2*M) >= Q+2
    assert 2*(Q+2) <= B and H >= B
    assert H == (4*M if g >= 4 else 24)
    assert g+C <= R and R-(B-1)+4*M-g >= H
    assert H < S and 2*(C-1) >= B
    assert min(6*M+8, 8*M+12) >= B+2*M
    # Worst r for each t. Keep the lower bounds rational.
    for t in range(2*M, H, 2*M):
        r = t+2*M-1
        assert 2*(K*t-r) >= 3*r*(2*Q+4+t)
        assert K*t >= r*(6*M+8+t)
    assert K-(4*M+4) >= 2*(6*M+6)
    assert 6*M+6-(4*M+3) >= 2*M
    assert K-B-4*M > 2*M and H+B <= K
    assert K+g+1 <= bound-1 and (bound+1)//2-g-1 > G
    if g >= 4:
        assert S < 16*M+5*G-3 and K < 17*M+5*G-3
        assert bound < 22*M+6*G-2
    assert bound < 50*G
    return Q, B, H, S, K, bound


print("g M Q B H R S K Lambda")
for g in range(3, limit+1):
    G = g+1
    m = next_order(G)
    for M in ({m, G, 2*G-1} if g >= 4 else {m}):
        B = 3*(6 if g == 3 else M)+G
        r0 = next_order(2*B-2)
        for R in {r0, 2*B-2, 4*B-5}:
            Q, B, H, S, K, bound = check(g, M, R)
            if M == m and R == r0:
                if g == 3:
                    assert (R, S, K, bound) == (42, 63, 82, 113)
                if g <= 15 or g in (50, 100, 1000, 10000, limit):
                    print(g, M, Q, B, H, R, S, K, bound)
print("Checked actual prime orders and numerical endpoints, 3 <= g <=", limit)
