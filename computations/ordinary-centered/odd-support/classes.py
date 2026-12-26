"""Enumerate weights of all parity subsets and test the class-count argument."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from random import Random


def supports(a, h, subsets, rng):
    k = len(h)
    sums = defaultdict(list)
    for x in subsets:
        sums[sum(v for i, v in enumerate(h) if x >> i & 1)].append(x)
    for w, same in sums.items():
        if len(same) < 2:
            continue
        neg = {x for u, xs in sums.items() if u < w for x in xs}
        yield same, neg
        for _ in range(2):
            if len(same) > 2:
                yield rng.sample(same, rng.randint(2, min(9, len(same)-1))), neg


def verify(h, support, neg, stats):
    k = len(h)
    classes = defaultdict(list)
    for i in range(k):
        col = tuple(x >> i & 1 for x in support)
        if min(col) == max(col):
            return
        classes[col].append(i)
    # Intersection of one-flip neighborhoods detects equality with an
    # opposite-parity distance, without a numerical tolerance.
    common = None
    for x in support:
        nbr = {x ^ (1 << i) for i in range(k)}
        common = nbr if common is None else common & nbr
        if not common:
            break
    if not common:
        assert len(neg) > 0, (h, support)
        stats["strict"] += 1
    stats["full"] += 1
    charges = Counter()
    cost = 0
    for col, group in classes.items():
        n = len(group)
        if n == 1:
            continue
        unequal = sum(h[i] != h[j] for i, j in combinations(group, 2))
        cost += unequal
        if not unequal:
            continue
        inside = [x for x, yes in zip(support, col) if yes]
        outside = [x for x, yes in zip(support, col) if not yes]
        if n >= 3:
            cnt = 0
            for i, j in combinations(group, 2):
                if h[i]+h[j] == 0:
                    continue
                elt = inside[0] if h[i]+h[j] > 0 else outside[0]
                val = elt ^ (1 << i) ^ (1 << j)
                assert val in neg
                charges[val] += 1
                cnt += 1
            assert unequal <= 3*cnt
            stats["large"] += 1
        else:
            i, j = sorted(group, key=lambda pos: h[pos])
            pair = (1 << i) | (1 << j)
            p, q = next((p, q) for p in inside for q in outside if p ^ q != pair)
            diff = p ^ q ^ pair
            bit = diff & -diff
            val = p ^ bit ^ (1 << j)
            if val not in neg:
                val = q ^ bit ^ (1 << i)
            assert val in neg
            charges[val] += 1
            stats["pairs"] += 1
    assert max(charges.values(), default=0) <= 2
    assert cost <= 6*len(neg)
    stats["peak cost"] = max(stats["peak cost"], cost)


if __name__ == "__main__":
    rng = Random(1225)
    for a in [0, 1]:
        stats = Counter()
        for k in range(3, 10):
            subsets = [v for v in range(1 << k) if v.bit_count() % 2 == a]
            for h in combinations_with_replacement(range(-2, 3), k):
                if not any(h):
                    continue
                for support, neg in supports(a, h, subsets, rng):
                    verify(h, support, neg, stats)
        assert min(stats[key] for key in ["strict", "large", "pairs"]) > 0
        print("parity", a, sorted(stats.items()))
