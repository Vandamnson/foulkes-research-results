"""Check recovery at fixed minimum count of small sites, independently of K."""
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement

P = 1009
assert all(P % i for i in range(2, 32))


def rank(columns):
    reduced = {}
    for g in columns:
        f = dict(g)
        while f:
            lead = max(f)
            if lead not in reduced:
                inv = pow(f[lead], -1, P)
                reduced[lead] = {j: t*inv % P for j, t in f.items()}
                break
            a = f[lead]
            for j, t in reduced[lead].items():
                v = (f.get(j, 0)-a*t) % P
                if v:
                    f[j] = v
                else:
                    f.pop(j, None)
    return len(reduced)

assert __debug__


def test(d, c, n):
    # c is the large-site threshold s+1. The top Y of degree d is odd.
    Y = (1 << d)-1

    def parity(x):
        return (d+1+x.bit_count()) % 2

    def normalize(cells):
        odd = [x for x in cells if parity(x)]
        if len(set(odd)) < len(odd):
            return (), 0
        inv = sum(a > b for k, a in enumerate(odd) for b in odd[k+1:])
        return tuple(sorted(cells)), (-1)**inv

    @cache
    def action(cells, i, up):
        terms = defaultdict(int)
        z = 1
        for j, x in enumerate(cells):
            y = x ^ (1 << i)
            if bool(x >> i & 1) != up and c <= y.bit_count() <= d-1:
                h = z*(-1)**(x & ((1 << i)-1)).bit_count()
                target, sig = normalize(cells[:j]+(y,)+cells[j+1:])
                if sig:
                    terms[target] += h*sig
            z *= (-1)**parity(x)
        return {k: v for k, v in terms.items() if v}

    def full(cells):
        F = {(Y,)+cells: 1}
        for i in range(d):
            G = defaultdict(int)
            for mon, val in F.items():
                for target, coeff in action(mon, i, False).items():
                    G[target] += val*coeff
            F = {k: v for k, v in G.items() if v}
        return F

    symbols = [x for x in range(Y) if x.bit_count() >= c]
    weights = defaultdict(list)
    for cells in combinations_with_replacement(symbols, n):
        if not normalize(cells)[1] or sum(x.bit_count() for x in cells) < (n+1)*c:
            continue
        weights[tuple(sum(x >> i & 1 for x in cells) for i in range(d))].append(cells)

    totals = [0, 0, 0]
    for wt, group in weights.items():
        cols = [{(i, t): v % P for i in range(d)
                 for t, v in action(m, i, True).items()} for m in group]
        k = len(group)-rank(cols)
        hits = 0
        if k:
            for m, column in zip(group, cols):
                out = full(m)
                hits += len(out)
                column.update({(d, t): v % P for t, v in out.items() if v % P})
            assert rank(cols) == len(group), (wt, group)
        totals = [x+y for x, y in zip(totals, (len(group), k, hits))]
    assert totals[1] > 0
    print(d, c, n, len(weights), *totals)


print('d large-threshold sites weights columns harmonic-dimension nonzero-coefficients')
for case in [(4, 2, 2), (5, 2, 2), (5, 2, 3), (5, 3, 3),
             (6, 3, 2), (6, 3, 3), (6, 4, 4)]:
    test(*case)
