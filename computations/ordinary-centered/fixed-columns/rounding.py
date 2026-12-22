"""Finite checks for the parity hull and the rounding in Lemma 4."""
from collections import Counter
from itertools import product
from random import Random

assert __debug__


def parity(d, e, n):
    vertices = list(product(range(2), repeat=d))
    wrong = [v for v in vertices if sum(v) % 2 != e]
    # Minimum number of opposite-parity subsets among integral arrays.
    costs = {(0,)*d: 0}
    for _ in range(n):
        new = {}
        for v in vertices:
            penalty = int(sum(v) % 2 != e)
            for b, cost in costs.items():
                x = tuple(i+j for i, j in zip(b, v))
                new[x] = min(new.get(x, n+1), cost+penalty)
        costs = new
    stats = Counter()
    for b, old in costs.items():
        target = max(0, max(n-sum(n-i if j else i for i, j in zip(b, v))
                            for v in wrong))
        assert old >= target
        stats["points"] += 1
        if target:
            assert old == target
            stats["outside"] += 1
        else:
            stats["integral excess"] += old != 0
    assert len(costs) == (n+1)**d
    return stats


def arrays(d, c, trials, rand):
    # The same block structure as U,Y. All rational counts have denominator 12.
    blocks = (range(d-c), range(d-c, d))
    pairs = [(i, i+1) for block in blocks for i in block[:-1]]
    masks = [j for j in range(1 << d) if j.bit_count() >= 2]
    groups = {}
    for j in masks:
        key = ((j & ((1 << (d-c))-1)).bit_count(), j.bit_count())
        groups.setdefault(key, []).append(j)
    earlier = [(j, j^(1 << a)^(1 << b)) for j in masks
               for block in blocks for b in block if j >> b & 1
               for a in block if a < b and not (j >> a & 1)]

    def check(tab):
        assert all(tab[i] <= tab[j] for i, j in earlier)

    def incidence(tab):
        return [sum(val for j, val in tab.items() if j >> i & 1) for i in range(d)]

    stats = Counter()
    for trial in range(trials):
        prices = [z for block in blocks
                  for z in sorted((rand.randrange(10) for _ in block), reverse=True)]
        def price(j):
            return sum(p for i, p in enumerate(prices) if j >> i & 1)
        counts = {}
        for group in groups.values():
            levels = sorted(set(map(price, group)))
            values = sorted(rand.randrange(1, 73) for _ in levels)
            lut = dict(zip(levels, values))
            counts.update({j: lut[price(j)] for j in group})
        check(counts)
        orig = incidence(counts)
        one = [0]*d
        for block in blocks:
            low = 0
            for i in reversed(block):
                one[i] = low+(-orig[i]-low) % 12
                low = one[i]
        b = [(x+y)//12 for x, y in zip(orig, one)]
        assert all(12*x == y+z for x, y, z in zip(b, orig, one))
        n = (sum(counts.values())+sum(one))//12 + 10*d*d*(4**d)
        table = {j: v//12 for j, v in counts.items()}
        changes = 0
        while True:
            B = incidence(table)
            diff = [B[i]-B[j]-b[i]+b[j] for i, j in pairs]
            if max(diff, default=0) <= 0:
                break
            i, j = pairs[diff.index(max(diff))]
            for t in range(1, max(table.values())+1):
                level = {x: 1 for x, y in table.items() if y >= t}
                m = incidence(level)
                if m[i] > m[j]:
                    break
            else:
                raise AssertionError("level not found")
            for x in level:
                table[x] -= 1
            check(table)
            after = incidence(table)
            assert all(after[p]-after[q] <= B[p]-B[q] for p, q in pairs)
            assert after[i]-after[j] < B[i]-B[j]
            changes += 1
            assert changes <= d*(1 << d)
        single = [v-y for v, y in zip(b, B)]
        assert min(single) >= 0 and all(single[i] >= single[j] for i, j in pairs)
        table.update({1 << i: v for i, v in enumerate(single)})
        table[0] = n-sum(table.values())
        assert min(table.values()) >= 0 and sum(table.values()) == n and incidence(table) == b
        stats["arrays"] += 1
        stats["repaired"] += changes > 0
        stats["layers removed"] += changes
        stats["ties"] += any(b[i] == b[j] for i, j in pairs)
        stats["multiple repairs"] += changes > 1
    return stats


if __name__ == "__main__":
    rand = Random(20261221)
    for d in range(2, 7):
        stats = parity(d, 0, 4)+parity(d, 1, 4)
        print("parity", d, dict(stats))
    total = Counter()
    for d in range(3, 9):
        stats = Counter()
        for c in range(d+1):
            stats.update(arrays(d, c, 120, rand))
        print("rounding", d, dict(stats))
        total.update(stats)
    assert total["multiple repairs"] > 0
    print("total rounding", dict(total))
