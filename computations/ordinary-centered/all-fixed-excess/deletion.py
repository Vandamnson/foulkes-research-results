"""Product-level test of Reassignment (1) and (4), including nonzero row losses."""
from collections import Counter
from itertools import product, combinations_with_replacement
from functools import cache
from strips import grouped, multiply, row, add_column, horizontal, times_row, partitions


@cache
def ground(k, s, odd):
    return Counter({add_column(shape, k): n
                    for shape, n in grouped(s-1, k, not odd).items()})


@cache
def allocations(s, cap, ell, u, e, P, odd):
    # Distribute losses before any polarization. Retain the original character
    # on each separate group to test ordinary branching independently.
    branch, after = Counter(), Counter()
    for a in combinations_with_replacement(range(min(s-1, e)+1), ell):
        if sum(a) > e:
            continue
        for b in combinations_with_replacement(range(e+1), u):
            if sum(a)+sum(b) != e:
                continue
            raw = Counter({():1})
            for entries, degree, parity in ((a, s-1, not odd), (b, cap, odd)):
                for loss, count in sorted(Counter(entries).items()):
                    raw = multiply(raw, grouped(degree-loss, count, parity))
            branch.update(raw)

            assert not any(a[:ell-P])
            adjusted = multiply(ground(ell-P, s, odd), grouped(cap, b.count(0), odd))
            for loss in a[ell-P:]:
                adjusted = times_row(adjusted, s-loss)
            for loss in b:
                if loss > 0:
                    adjusted = times_row(adjusted, cap-loss)
            after.update(adjusted)
    return branch, after


for odd in (False, True):
    counts = Counter()
    for s, ell, u in product(range(2,5), range(2,5), range(3)):
        for cap in (s+1,s+2):
            if (s-1)*ell + cap*u > 16:
                continue
            D = multiply(grouped(s-1, ell, not odd), grouped(cap, u, odd))
            for e in range(min(s, ell)):
                for P in range(max(1,e), ell):
                    branch, after = allocations(s, cap, ell, u, e, P, odd)
                    expected = Counter()
                    for shape, n in D.items():
                        for shrunk in partitions(sum(shape)-e):
                            if horizontal(shape, shrunk, e):
                                expected[shrunk] += n
                        if row(shape, ell) != e:
                            continue
                        shorter = shape[:ell]+shape[ell+1:]
                        assert horizontal(shape, shorter, e)
                        eta = add_column(shorter, ell)
                        assert n <= branch[shorter] <= after[eta]
                        counts['coefficient'] += 1
                        counts['e positive'] += e > 0
                        counts['strict'] += n < after[eta]
                        counts['multiple'] += n > 1
                    assert expected == branch
                    counts['branch'] += len(branch)
    print('alternating' if odd else 'symmetric', sorted(counts.items()))
