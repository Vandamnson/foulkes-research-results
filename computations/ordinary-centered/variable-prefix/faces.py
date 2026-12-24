"""Fractional price ties, lost scalar moments, slice counts and the price gap."""
from collections import Counter
from itertools import combinations_with_replacement
from balance import dot, points
assert __debug__


def weight(p, v, cap, mode):
    # All occupations multiplied by four. Ties need not respect permutations.
    if dot(p, v) < cap:
        return 4
    return (0, 4, sum((i+1)*x for i, x in enumerate(v)) % 5)[mode]


def check():
    stats = Counter()
    for cap in (9, 13, 17):
        for tail in combinations_with_replacement((2, 3, 5, 7, 8, cap), 3):
            p = (1,)+tail
            values = points(p, cap)
            for n in (2, 3):
                face = [v for v in values if not any(v[n:])]
                outside = [v for v in values if any(v[n:])]
                counts = [sum(dot(p, v) <= x for v in face) for x in range(cap+1)]
                m = n+1
                for c in p[1:n]:
                    if 2*c <= cap:
                        J = sum(v[0] == 0 and dot(p, v) <= c for v in face)
                        assert counts[cap] <= (n+1)*J*counts[cap-c]
                        for d in p[n:]:
                            if cap-d >= c:
                                F = sum(max(0, cap-d-dot(p, v)) for v in face if v[0] == 0)
                                assert m*F >= (cap-d)*J
                                stats["crossing and derivative bounds"] += 1
                    for x in range(c, cap+1):
                        moment = sum(counts[y] for y in range(x-c, -1, -c))
                        assert counts[x-c]*counts[cap] <= m*counts[x]*counts[cap-c]
                        if 2*m*counts[cap-c] <= counts[cap]:
                            assert moment*counts[cap] <= 2*m*counts[cap-c]*counts[x]
                            stats["geometric bounds for repeated units"] += 1
                for mode in range(3):
                    occ = {v: weight(p, v, cap, mode) for v in values}
                    def mass(s):
                        return sum(occ[v] for v in s)
                    def mu(s, i):
                        return sum(v[i]*occ[v] for v in s)
                    B_lost = mu(outside, 0)
                    squares = sum(mu(values, i)**2 for i in range(n, len(p)))
                    assert 8*B_lost <= squares
                    stats["face deletions"] += 1
                    stats["nonintegral ties"] += any(0 < w < 4 for w in occ.values())
                    for s in (face, outside):
                        slack = 4*sum(cap-dot(p, v) for v in s)
                        for i in range(n):
                            assert p[i]*mu(s, i) <= slack <= p[i]*(mu(s, i)+mass(s))
                            stats["telescoping bounds"] += 1
                    if 2*p[n] > cap:
                        assert all(sum(v[n:]) == 1 for v in outside)
                        for i in range(n, len(p)):
                            assert mu(values, i) <= 4*counts[cap-p[i]]
                            assert mu(values, i) >= 4*(cap-p[i])
                            stats["exclusive discarded axes"] += 1
                        if p[n-1]+1 < p[n]:
                            cut = cap-p[n-1]-1
                            assert 4*counts[cut]-mu(values, n) >= 4*(p[n]-p[n-1]-1)
                            stats["strict positive space gaps"] += 1
    # At strict cost below 1, a single deleted unit leaves q scalar points.
    for q in (2, 11, 101, 1009):
        cap = 2*q+1
        p = (1, cap-q)
        omitted = [v for v in points(p, cap-1) if v[1]]
        assert sum(v[1] for v in omitted) == q
        assert 2*sum(v[0] for v in omitted) == q*(q-1)
        print("twice lost scalar moment over square", q-1, "/", q)
    assert min(stats.values()) > 0
    for name, count in sorted(stats.items()):
        print(name, count)


if __name__ == "__main__":
    check()
