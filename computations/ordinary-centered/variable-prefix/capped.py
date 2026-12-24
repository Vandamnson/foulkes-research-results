"""Exact conditional price tests at integer base-two log odds."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
assert __debug__


def occupation(log_odds, exterior=True):
    a = Q(2)**log_odds
    return a/(1+a) if exterior else a/(1-a)


def check():
    stats = Counter()
    for cap in (1, 3, 7):
        for W in (4, 7, 11):
            for rates in ((1, 2, W, W+5), (1, W-1, W+2, 2*W), (2, 3, W, 3*W)):
                terms = Counter()
                for v in product(range(cap+1), repeat=4):
                    if sum(v) > cap:
                        continue
                    h = sum(v[2:])
                    energy = sum(x*y for x, y in zip(v, rates))
                    w = occupation(W-energy)
                    active = sum(x*y for x, y in zip(v[:2], rates))
                    charge = active+W*h
                    over = max(W-charge, 0)+(charge-W)*w
                    if h == 0:
                        assert over == abs(W-energy)*occupation(-abs(W-energy))
                        stats["active slack identities"] += 1
                    else:
                        assert over == (active+W*(h-1))*w
                        terms[v[2:], "mass"] += w
                        terms[v[2:], "cost"] += active*w
                        terms[v[2:], "extra"] += (h-1)*w
                        stats["inactive charges"] += 1
                        if h == 1 and not active and energy > W:
                            assert over == 0 and (energy-W)*w > 0
                            stats["uncapped extra losses"] += 1
                for u in sorted({k[0] for k in terms}):
                    mass = terms[u, "mass"]
                    assert terms[u, "cost"] <= 2*mass*sum(Q(b, 2**b-1) for b in rates[:2])
                    h = sum(u)
                    assert terms[u, "extra"] <= (
                        (h-1)*Q(2)**(-(h-1)*W)*Q(2**rates[0], 2**rates[0]-1)
                        *Q(2**rates[1], 2**rates[1]-1))
                    stats["conditional mean bounds"] += 1
    for exterior in (False, True):
        for origin, b, cap in product(range(-7, 1), (1, 2, 3, 5), (1, 3, 7, 22)):
            if origin == 0 and not exterior:
                continue
            seq = [occupation(origin-i*b, exterior) for i in range(cap+1)]
            mean = sum(i*w for i, w in enumerate(seq))/sum(seq)
            assert mean <= Q(1+int(exterior), 2**b-1)
            stats["truncated single lines"] += 1
    for name, count in sorted(stats.items()):
        print(name, count)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    check()
