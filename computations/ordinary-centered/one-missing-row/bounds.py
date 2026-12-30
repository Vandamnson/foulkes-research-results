"""Sufficient inequalities, multiplicities and color choices for one missing row."""
from collections import Counter

assert __debug__
counts = Counter()


def cutoff(s, J, B, M, v):
    a = max((25*s+31)//2, M+4*s+12)
    q, D = a+s, B+v
    order = min(D, 3*(s+v))
    assert J*(q-D-s-order-1)+B >= q
    assert q-D-s-order >= 1
    assert q-D > s+M-B
    assert a-1-M+B >= B+v
    assert q-B > 2*s
    assert 2 <= v <= (3*s+1)//2+4
    counts["degree and support bounds"] += 1


for s in range(2, 121):
    for B in range(2, 2*s+1):
        # The product is largest at the most balanced split of B.
        needed = (B//2+1)*(B-B//2+1)//2
        for parity in range(2):
            shifts = [v for v in range(2, s+5) if v % 2 == parity]
            available = sum((B+v-1)//2 for v in shifts)
            assert available >= needed
            counts["two-slot assignment counts"] += 1
        cutoff(s, 2, B, B, s+4)
    for J in (3, 4):
        for B in range(J, J*s+1):
            c = (B+1)//2+2 if J == 3 else (B+3)//4+2
            seen = set()
            for R2 in range(B//2+1):
                R1, m = B-R2, (R2+J-1)//J
                b = 1 if R2+c > R1+1 else 2
                n = m+c
                assert R2-m < n
                assert 2*(R2-m)+n <= (J-1)*(n-1)
                pair = tuple(sorted((R1+b, R2+c)))
                assert pair[0] != pair[1] and pair not in seen
                seen.add(pair)
                counts["ordered totals and truncation"] += 1
            cutoff(s, J, B, B, c+2)
    for J in range(5, 121):
        for B in (J, J*(s+1)//2, J*s):
            for M in (B, B+2*s, 3*B):
                cutoff(s, J, B, M, 2)

# Explicit realizations of each ordered two-slot bidegree.
for s in range(2, 33):
    for r1 in range(1, s+1):
        for r2 in range(r1, s+1):
            for v in range(2, s+5):
                D = r1+r2+v
                for B2 in range(1, (D-1)//2+1):
                    B1 = D-B2
                    # Greedily fill the rest of slot one after placing both colors.
                    x = min(B1, r1+v-1)
                    z = r1+v-x
                    assert 1 <= x <= B1 and 1 <= z <= B2
                    assert B1-x+B2-z == r2
                    counts["two-slot colorings"] += 1
for key in sorted(counts):
    print(key, counts[key])
