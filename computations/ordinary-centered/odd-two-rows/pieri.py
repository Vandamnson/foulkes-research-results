"""Two-row bounds by explicit partitions and small-site counts."""
from itertools import product

assert __debug__


def partitions(total, length, cap):
    if not total:
        yield (0,)*length
    elif length:
        for first in range(min(cap, total), 0, -1):
            for tail in partitions(total-first, length-1, first):
                yield (first,)+tail


def transpose(la):
    return tuple(sum(v >= i for v in la) for i in range(1, la[0]+1))


pieri = saturated = 0
for s in range(2, 8):
    for t in range(12):
        for tau in partitions(t, s, t):
            F = t-len(transpose(tau))
            # All possibilities with first-row increment at most seven.
            increments = [range(8)]+[range(u-v+1) for u, v in zip(tau, tau[1:])]
            for add in product(*increments):
                h0 = sum(add)
                if h0 > 7:
                    continue
                kappa = tuple(i+j for i, j in zip(tau, add))
                kt, tt = transpose(kappa), transpose(tau)
                assert all(0 <= v-(tt[i] if i < len(tt) else 0) <= 1
                           for i, v in enumerate(kt))
                assert sum(kappa[:2]) >= t-F+h0
                pieri += 1
                saturated += sum(kappa[:2]) == t-F+h0

counts = sharp = 0
for a in range(5, 16, 2):
    for j in range(1, a+1):
        k = a-j
        for w in range(k+1):
            p = k-w
            for U in range(w, a):
                for d in range(w, U+1):
                    for D in range(k+U-d+1):
                        for M in range(k+U-d-D+1):
                            h0 = max(0, j-D-M)
                            total = k-D+U-d-M
                            for n0 in range(min(p, 1)+1):
                                for t in range(p-n0+1):
                                    other = p-n0-t
                                    if total < t+2*other or (not other and total != t):
                                        continue
                                    bound = a-2*w-2-U+d
                                    assert h0+t >= bound
                                    counts += 1
                                    sharp += h0+t == bound
print("horizontal strips", pieri, "sharp", saturated)
print("integer counts in (5)", counts, "sharp", sharp)
