"""Check the completed-complex shift for a labelled factor in Section 6."""
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement, product

P = 1009
assert __debug__ and all(P % i for i in range(2, 32))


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


def matrices(dim, n, threshold, p, part):
    masks = [v for v in range(1 << dim) if v.bit_count() >= threshold]
    levels = [i for i in range(1 << dim)
              if part == "full" or (i.bit_count() >= threshold) == (part == "high")]
    degrees = {}
    images = {}
    rank_by_degree = {}
    for m in range(-2, 2):
        basis = [row+(b,) for row in product(masks, repeat=n) for b in levels]
        groups = defaultdict(list)
        marker = m if m >= 0 else -1-m

        @cache
        def D(i, sites):
            sign = 1
            out = []
            for j, v in enumerate(sites):
                stop = threshold if j < n or part == 'high' else 0
                if v >> i & 1 and v.bit_count() > stop:
                    lower = sites[:j]+(v ^ 1 << i,)+sites[j+1:]
                    out.append((lower, sign*(-1)**(v & ((1 << i)-1)).bit_count()))
                sign *= (-1)**(v.bit_count()+p)
            return out

        for slot in basis:
            d = sum(x.bit_count() for x in slot)+(m if m >= 0 else m+1-dim)
            for mon in combinations_with_replacement(range(dim), marker):
                col = defaultdict(int)
                if m == -1:
                    w = {slot: 1}
                    for i in range(dim):
                        v = defaultdict(int)
                        for z, t in w.items():
                            for k, sign in D(i, z):
                                v[k] += sign*t
                        w = v
                    for k, t in w.items():
                        col[k, ()] += t
                else:
                    for i in (range(dim) if m >= 0 else mon):
                        if m >= 0:
                            term = tuple(sorted(mon+(i,)))
                        else:
                            j = mon.index(i)
                            term = mon[:j]+mon[j+1:]
                        for k, sign in D(i, slot):
                            col[k, term] += sign
                images[m, slot, mon] = {k: v % P for k, v in col.items() if v % P}
                groups[d].append(images[m, slot, mon])
        for d, columns in groups.items():
            degrees[m, d] = len(columns)
            rank_by_degree[m, d] = rank(columns)
    for (m, slot, mon), col in images.items():
        if m == 1:
            continue
        out = defaultdict(int)
        for (sites, nu), t in col.items():
            for w, u in images[m+1, sites, nu].items():
                out[w] += t*u
        assert all(x % P == 0 for x in out.values())

    dims = {}
    for (m, d), size in degrees.items():
        if m not in (-1, 0):
            continue
        h = size-rank_by_degree[m, d]-rank_by_degree.get((m-1, d), 0)
        assert h >= 0
        dims[m, d] = h
    return dims


print("dim ordinary-factors comparisons nonzero sum-of-dimensions modulo", P)
for d, n in [(2, 1), (2, 2), (3, 1), (3, 2), (4, 1)]:
    checks = positive = total = 0
    for s, p in product(range(1, d+1), range(2)):
        hi, lo, full = [matrices(d, n, s, p, x) for x in ("high", "low", "full")]
        assert not any(full.values())
        for k in set(t for _, t in hi.keys() | lo.keys()):
            size = hi.get((-1, k), 0)
            assert size == lo.get((0, k), 0)
            checks += 1
            positive += size > 0
            total += size
    print(d, n, checks, positive, total)
