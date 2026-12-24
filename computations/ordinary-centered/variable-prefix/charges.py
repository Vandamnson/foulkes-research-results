"""Exterior marked letters in (22)-(23). Prices are scaled by cap."""
from collections import Counter
from itertools import product
from random import Random
from balance import dot, points
assert __debug__


def check():
    stats = Counter()
    rng = Random(710)
    for cap in (7, 11, 14):
        for p in ((1, 2, 3, 4), (2, 2, 3, 5), (1, 3, 4, 5), (2, 3, 6, 7)):
            for t in (2, 3):
                sites = points(p, cap)
                extra = sum(cap-dot(p, v) for v in sites if any(v[t:]))
                # Coordinates on D are positive auxiliary letters. Append a positive
                # and a negative color outside D as independent auxiliary variables.
                exterior, multiset = [], []
                for v in product(range(4), repeat=t):
                    for w in product(range(cap//min(p[t:])+1), repeat=len(p)-t):
                        for plus, minus in product(range(3), repeat=2):
                            l = sum(w)+plus+minus
                            if not l:
                                continue
                            price = dot(p[:t], v)
                            charge = sum((cap-a)*b for a, b in zip(p[t:], w))
                            cost = price+cap*(l-1)-charge
                            assert cost == price+dot(p[t:], w)-cap+cap*(plus+minus)
                            if cost < 0:
                                assert not plus and not minus and sum(w) > 0
                            assert cost+cap >= 0
                            exterior.append(cost)
                            multiset.append(cost+cap)
                # Finish the scalar lines beyond the sampling box.
                exterior.extend(dot(p, v)-cap for v in sites if any(v[t:]) and max(v[:t]) >= 4)
                negative = [x for x in exterior if x < 0]
                assert sum(negative) == -extra
                stats["sharp negative sums"] += 1
                if negative:
                    assert sum(negative)+negative[0] < -extra
                    stats["failures if one exterior letter repeats"] += 1
                for _ in range(250):
                    cost = sum(rng.sample(exterior, 22))+sum(rng.choices(multiset, k=7))
                    assert cost >= -extra
                    stats["mixed site selections"] += 1
                for j in (1, 3, 5):
                    for _ in range(40):
                        budget = tuple(sorted((rng.randrange(18) for _ in p), reverse=True))
                        full = dot(p, budget)+sum(cap-dot(p, v) for v in sites)
                        face = sum(a*(b-j) for a, b in zip(p[:t], budget))
                        face += sum(cap-dot(p, v) for v in sites if not any(v[t:]))
                        discarded = budget[t:]
                        cost = sum((cap-a)*max(0, b-j) for a, b in zip(p[t:], discarded))
                        assert face-full+cap*sum(abs(b-j) for b in discarded) <= (
                            cost-extra+j*cap*len(discarded))
                        stats["budget subtractions"] += 1
    assert min(stats.values()) > 0
    for name, count in sorted(stats.items()):
        print(name, count)


if __name__ == "__main__":
    check()
