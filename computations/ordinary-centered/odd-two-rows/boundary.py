"""Check the numerical implications over a superset of possible profiles."""
from collections import Counter
from math import comb

assert __debug__
counts = Counter()
for a in range(3, 142, 2):
    for s in range(2, a):
        H = s - 1
        for U in range(1, H):
            delta = H - U
            P = a + U - s
            assert (3*P+s <= 3*a-7) == (2*H > 3*U+4)
            if a < max(U+2*delta+2, 2*U+7):
                continue
            counts["admissible numerical triples"] += 1
            assert P >= s and a > s+2
            for L in range(1, a):
                B = a-L
                M = s-comb(L, 2)
                if M <= 0:
                    counts["one-site"] += 1
                elif L <= delta+1:
                    assert B > s
                    counts["direct"] += 1
                else:
                    assert 2*H <= 3*U+4 and L >= 3
                    assert B-s >= 4 and B-2*M >= 6
                    assert M <= min(B//2, B-B//2)-3
                    counts["mixed"] += 1
    for T in range(1, a-1):
        for C in range(1, a-T):
            for H in range(1, T+1):
                # Endpoints of every interval S with Delta>0, (2) and U>0.
                start = max(H+C-1, T-H+1)
                stop = min(T, (T-C-4)//2+T-H+1)
                if start >= stop:
                    continue
                for S in {start, stop-1}:
                    U = H+S-T
                    assert 0 < U < H and T > 2*U+3+C
                    assert a >= max(U+2*(T-S)+2, 2*U+7)
                counts["admissible shape intervals"] += 1

# Boundary family missing both tail-excess hypotheses.
for m in range(3, 81):
    a, s = 4*m+1, 3*m-1
    q = a+s
    tail = [q]+[a]*(a-4)+[7, 1]
    for g in (1, 2, 3, s, 2*s+1):
        first = a*(a+g)-sum(tail)
        assert len(tail) == a-1 and first >= q
        P = sum(max(x-a, 0) for x in tail)
        U = P+s-a
        bound = {1: 22, 2: 222, 3: 206}.get(g, 63*g+48)
        assert 3*P+s == 3*a-7 and U > 0
        assert first-q == a*g+U-1 and a < bound+2*U
        counts["boundary family"] += 1
for key in sorted(counts):
    print(key, counts[key])
