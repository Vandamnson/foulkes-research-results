"""Exact checks of (4), (6), and the geometric selection in Section 9."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

shapes = prefixes = prices = 0
for b in range(2, 9):
    harmonic = [F(0)]
    for i in range(1, 2*b+1):
        harmonic.append(harmonic[-1]+F(1, i))
    # Sum harmonic differences before the upper bound by log binomial.
    bounds = [2*n+2*sum(harmonic[j+n]-harmonic[j] for j in range(1, b+1))
              for n in range(b+1)]
    for cols in combinations_with_replacement(range(b), b):
        if cols[-1] == 0:
            continue
        lam = [sum(m > i for m in cols) for i in range(b)]
        costs = [F(0)]*b
        for i in range(b):
            for j in range(i+1, b):
                term = F(1, lam[i]-lam[j]+j-i)
                for m in range(i+1, j+1):
                    costs[m] += term
        # The top n prices check all subsets of n listed columns.
        ordered = sorted((costs[m]/m for m in cols if m), reverse=True)
        price = F(0)
        for n, p in enumerate(ordered, 1):
            price += p
            assert price <= bounds[n]
            prefixes += 1
        for e in range(1, b):
            assert sum(costs[m] for m in cols if m <= e) <= e*b
            prices += 1
        shapes += 1
print("Shapes, extremal subsets, cutoffs:", shapes, prefixes, prices)

count = 0
for n in product(range(5), repeat=7):
    if not any(n):
        continue
    score = [k*k*2**i for i, k in enumerate(n)]
    weight = [k*2**i for i, k in enumerate(n)]
    keep = [i for i, v in enumerate(score) if v > max(score[i+1:], default=0)]
    assert 4*sum(weight[i] for i in keep) >= sum(weight)
    for j in range(len(n)):
        if n[j] and j not in keep:
            assert any(i > j and score[i] >= score[j] for i in keep)
    spaced = max(([i for i in keep if i % 4 == s] for s in range(4)),
                 key=lambda ids: sum(weight[i] for i in ids))
    assert 16*sum(weight[i] for i in spaced) >= sum(weight)
    for left, right in zip(spaced, spaced[1:]):
        assert right-left >= 4 and n[left] > 4*n[right]
    count += 1
print("Positive total weight profiles checked:", count)
