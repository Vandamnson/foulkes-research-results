"""Exact highest-space tests on the residual exterior symbols in Sections 2 and 4."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product

assert __debug__


def rank(columns):
    pivots = {}
    for col in columns:
        v = {k: Fraction(c) for k, c in col.items() if c}
        while v:
            row = max(v)
            a = v[row]
            if row not in pivots:
                pivots[row] = {k: c/a for k, c in v.items()}
                break
            for k, c in pivots[row].items():
                w = v.get(k, 0)-a*c
                if w:
                    v[k] = w
                else:
                    v.pop(k, None)
    return len(pivots)


def sign(x, i):
    return (-1)**(x & ((1 << i)-1)).bit_count()


def inversion(p):
    return (-1)**sum(t > u for j, t in enumerate(p) for u in p[j+1:])


@cache
def ordered(term, odd):
    if not odd:
        return tuple(sorted(term)), 1
    if len(set(term)) != len(term):
        return (), 0
    return tuple(sorted(term)), inversion(term)


def test(d, s, N, j):
    q = d+1
    odd = (s+q) % 2

    def sites(size, count):
        seq = [sum(1 << i for i in t) for t in combinations(range(d), size)]
        enum = combinations if (size+q) % 2 else combinations_with_replacement
        return list(enum(seq, count))

    def terms(low, small):
        hw = Counter()
        for slot, block in enumerate(low+small):
            for i in range(d-1):
                if block >> i & 3 != 2:
                    continue
                # Adjacent replacements have exterior sign +1.
                if slot < j:
                    key, c = ordered(low[:slot]+(block ^ (3 << i),)+low[slot+1:], 1-odd)
                    hw[(0, i, key, small)] += c
                else:
                    b = slot-j
                    key, c = ordered(small[:b]+(block ^ (3 << i),)+small[b+1:], odd)
                    hw[(0, i, low, key)] += c

        def feed(letters):
            out = hw.copy()
            for u in letters:
                for tags in permutations(u):
                    c = inversion(tags)
                    new = []
                    for i, x in zip(tags, low):
                        if x >> i & 1:
                            break
                        c *= sign(x, i)
                        new.append(x | 1 << i)
                    else:
                        key, ratio = ordered(tuple(new)+small, odd)
                        out[(1, u, key)] += c*ratio
            return out

        return (hw, feed(combinations(range(d), j)),
                feed([(d-1, d)]) if j == 2 else None)

    groups = defaultdict(list)
    for low, small in product(sites(s-1, j), sites(s, N-j)):
        xi = tuple(sum(m >> i & 1 for m in low+small) for i in range(d))
        if xi == tuple(sorted(xi, reverse=True)):
            groups[xi].append((low, small))
    stats = [0]*6
    for xi, cols in groups.items():
        data = [terms(*m) for m in cols]
        hw = len(cols)-rank(row[0] for row in data)
        if not hw:
            continue
        null = len(cols)-rank(row[1] for row in data)
        mu1 = sum(x > 0 for x in xi)
        mu2 = sum(x > 1 for x in xi)
        if null:
            assert mu1+j >= q
            if mu1 < d:
                assert q-(mu1+j-q)-mu2 <= N, (xi, null)
        stats[0] += 1
        stats[1] += hw
        stats[2] += null
        if j == 2:
            partial_null = len(cols)-rank(row[2] for row in data)
            assert partial_null <= null
            if partial_null:
                assert mu1 == d and q+1-mu2 <= N, xi
            stats[3] += partial_null
            stats[4] += null-partial_null
            if xi[-1] == 1:
                stats[5] += null-partial_null
    print(d, s, N, j, *stats, flush=True)
    ordered.cache_clear()
    return stats


if __name__ == "__main__":
    print("d s N j labels highest failed partial-null recovered recovered-c-once")
    stats = []
    for d, s, N in [(3,2,4), (4,2,5), (5,2,5), (6,2,5), (4,3,4),
                    (5,3,4), (6,3,4), (7,3,4), (6,4,4)]:
        for j in range(2, min(d, N)+1):
            stats.append(test(d, s, N, j))
    print("sums", *map(sum, zip(*stats)))
