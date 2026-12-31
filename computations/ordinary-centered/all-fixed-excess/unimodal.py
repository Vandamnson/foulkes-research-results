"""Two horizontal strips with an intermediate length restriction, Reassignment (6)."""
from collections import Counter, defaultdict
from strips import partitions, extensions, row


def by_chains(core, k, total):
    values = defaultdict(Counter)
    for r in range(total + 1):
        for part in extensions(core, r):
            if len(part) <= k:
                for psi in extensions(part, total-r):
                    values[psi][r] += 1
    return values


def by_intervals(core, k, psi):
    coeff = Counter({0: 1})
    for i in range(k):
        lo = max(row(core, i), row(psi, i+1))
        hi = row(psi, i) if i == 0 else min(row(psi, i), row(core, i-1))
        nxt = Counter()
        for size, count in coeff.items():
            for z in range(lo, hi+1):
                nxt[size + z - row(core, i)] += count
        coeff = nxt
    return coeff


for k in range(1, 6):
    polynomials = tests = strict = tight = outside = multiple = 0
    for size in range(10):
        for xi in partitions(size):
            if len(xi) > k:
                continue
            for total in range(1, 11):
                for psi, a in by_chains(xi, k, total).items():
                    assert a == by_intervals(xi, k, psi)
                    polynomials += 1
                    L, U = min(a), max(a)
                    assert L+U == total - min(row(xi, k-1), row(psi, k))
                    assert all(a[j] == a[L+U-j] for j in range(L, U+1))
                    assert all(a[j] <= a[j+1] for j in range(L, (L+U)//2))
                    for r in a:
                        w = total-r
                        for d in range(r+1, total+1):
                            if w >= d + row(xi, k-1):
                                assert a[d] >= a[r]
                                tests += 1
                                strict += a[d] > a[r]
                                tight += w == d + row(xi, k-1)
                                multiple += a[r] > 1
                            elif w >= d:
                                outside += a[d] < a[r]
    print('k', k, 'polynomials', polynomials, 'tests', tests, 'strict', strict,
          'tight hypothesis', tight, 'multiple', multiple, 'outside failures', outside)

sharp = 0
for k in range(1, 13):
    for s in range(1, 9):
        for d in range(1, 11):
            a = by_intervals((s,)*k, k, (s+d-1,)+(s,)*k)
            assert a[0] == 1 and a[d] == 0
            sharp += 1
print('sharp bound examples', sharp)
