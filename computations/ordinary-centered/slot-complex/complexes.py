"""Exact checks of (4)-(10), in individual weights. Uses only integer arithmetic."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

assert __debug__


def parity(n):
    return (-1)**(n % 2)


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


@cache
def vectors(weight):
    return tuple(product(*(range(x+1) for x in weight)))


def sites(weight, limit, floor=0, start=(), wedge=False):
    """Nonempty monomials in increasing order. Wedges have exact length."""
    if not any(weight):
        if not wedge or limit == 0:
            yield ()
        return
    if limit == 0 or wedge and sum(weight) < limit*(floor+1):
        return
    if limit == 1:
        if sum(weight) > floor and weight >= start and (not wedge or weight != start):
            yield (weight,)
        return
    for v in vectors(weight):
        if v < start or wedge and v == start or sum(v) <= floor:
            continue
        rest = sub(weight, v)
        if any(rest) and rest < v:
            continue
        for tail in sites(rest, limit-1, floor, v, wedge):
            yield (v,)+tail


def forms(weight):
    """Mask order a_1,...,a_r,b_1,...,b_r,w. Subtract the exterior weight."""
    r = len(weight)-1
    for mask in range(1 << (2*r+1)):
        site = list(weight)
        for i in range(2*r):
            if mask >> i & 1:
                site[i % r + 1] -= 1
                if i >= r:
                    site[0] += 1
        site[0] -= mask >> (2*r)
        if min(site) >= 0:
            yield mask, tuple(site)


def basis(weight, n, f, s, quotient=False):
    """In degree s=0, n=combined degree gives the stable limit."""
    for mask, total in forms(weight):
        if s:
            for cost in vectors(total):
                for upper in sites(cost, s, f, wedge=True):
                    for pos in sites(sub(total, cost), n-s):
                        yield pos, upper, mask
        else:
            for pos in sites(total, sum(total) if quotient else n):
                if not quotient or len(pos) > n:
                    yield pos, (), mask


def label(state, r):
    pos, upper, mask = state
    sizes = [sum(v[1:]) for v in pos]
    tag = sum(x > 0 for x in sizes)+sum(sum(v[1:]) for v in upper)
    return (tag+(mask & ((1 << (2*r))-1)).bit_count(), max(sizes, default=0))


def insert(mask, i):
    return parity((mask & ((1 << i)-1)).bit_count())


def differential(state, r, cut_support):
    pos, upper, mask = state
    out = Counter()
    for side, slots in enumerate((pos, upper)):
        for k, v in enumerate(slots):
            for i in range(r if side else 0, 2*r+(1-side)):
                if mask >> i & 1:
                    continue
                axis = 0 if i == 2*r else 1+i % r
                if not v[axis]:
                    continue
                c = insert(mask, i)*v[axis]
                t = list(v)
                t[axis] -= 1
                if r <= i < 2*r:
                    t[0] += 1
                t = tuple(t)
                rest = slots[:k]+slots[k+1:]
                if side:
                    if t in rest:
                        continue
                    c *= parity(k+sum(x < t for x in rest))
                new = tuple(sorted(rest+(t,))) if any(t) else rest
                p, u = (pos, new) if side else (new, upper)
                if len(p) > cut_support:
                    out[p, u, mask | (1 << i)] += c
    for i in range(r):
        # -w wedge b_i times contraction with a_i.
        if mask >> i & 1 and not (mask >> (r+i) & 1 or mask >> (2*r)):
            c = -insert(mask, i)
            t = mask ^ (1 << i)
            c *= insert(t, r+i)
            t |= 1 << (r+i)
            c *= insert(t, 2*r)
            out[pos, upper, t | (1 << (2*r))] += c
    return {t: c for t, c in out.items() if c}


def rank(columns):
    """Fraction-free sparse elimination. Divide by common content after each step."""
    pivots = {}
    for col in columns:
        v = col.copy()
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                break
            other = pivots[i]
            a, b = v[i], other[i]
            w = {k: b*z for k, z in v.items()}
            for k, z in other.items():
                w[k] = w.get(k, 0)-a*z
            v = {k: z for k, z in w.items() if z}
            if v:
                scale = gcd(*v.values())
                if scale > 1:
                    v = {k: z//scale for k, z in v.items()}
    return len(pivots)


def cohomology(degrees, cols, which):
    index = set(which)
    sizes, ranks = Counter(), Counter()
    maps = {i: {j: c for j, c in cols[i].items() if j in index} for i in index}
    for i in index:
        sizes[degrees[i]] += 1
        square = Counter()
        for j, a in maps[i].items():
            assert degrees[j] == degrees[i]+1
            for k, b in maps[j].items():
                square[k] += a*b
        assert not any(square.values())
    for d in sizes:
        ranks[d] = rank(maps[i] for i in sorted(index) if degrees[i] == d)
    h = {d: sizes[d]-ranks[d]-ranks[d-1] for d in sizes}
    assert min(h.values(), default=0) >= 0
    assert sum(parity(d)*(sizes[d]-h[d]) for d in sizes) == 0
    return tuple(h.get(d, 0) for d in range(max((d for d in h if h[d]), default=-1)+1))


def check(weight, n, f, s, J):
    r = len(weight)-1
    assert n-s > J and f > J and weight[0] >= sum(weight[1:])
    states = list(basis(weight, n, f, s, quotient=(s == 0)))
    indices = {v: i for i, v in enumerate(states)}
    assert len(indices) == len(states)
    labels = [label(v, r) for v in states]
    degrees = [v[2].bit_count() for v in states]
    cols = []
    for i, v in enumerate(states):
        col = {indices[t]: c for t, c in differential(v, r, -1 if s else n).items()}
        for j in col:
            assert labels[i][0] <= labels[j][0] and labels[i][1] >= labels[j][1]
        cols.append(col)
    high = {i for i, (t, m) in enumerate(labels) if t > J}
    whole = set(range(len(states)))
    low = whole-high
    big = {i for i in low if labels[i][1] > J}
    cut = low-big
    parts = (whole, low, cut, big, high)
    data = [cohomology(degrees, cols, part) for part in parts]
    limit = 1+(J//(n-s-J) if s else 4*J//(n+1-J))
    assert len(data[0]) <= 1
    assert all(len(h)-1 <= limit for h in data[1:4])
    assert len(data[4])-1 <= limit+1
    F, L, C, G, H = (sum(parity(i)*z for i, z in enumerate(h)) for h in data)
    assert F == L+H and L == C+G
    print(('Q' if not s else 'C'), weight, (n, f, s, J), 'sizes', tuple(map(len, parts)),
          'H', *[h if h else '-' for h in data])
    return len(states), sum(map(len, cols)), len(big), len(high)


if __name__ == "__main__":
    print("type weight (n,f,s,J) sizes and H dimensions in order full low cut big high")
    rows = [
        ((3, 2, 1), 3, 4, 0, 2), ((4, 3, 1), 4, 5, 0, 3),
        ((4, 2, 2), 5, 4, 0, 2), ((5, 3, 1), 6, 4, 0, 2),
        ((4, 2, 1, 1), 5, 6, 0, 3), ((5, 5), 4, 4, 0, 3),
        ((7, 2, 2), 5, 4, 0, 1), ((6, 2, 2), 7, 4, 0, 1),
        ((3, 2, 1), 4, 3, 1, 2), ((4, 2, 2), 5, 4, 1, 3),
        ((4, 2, 2), 7, 3, 1, 2), ((5, 3, 1), 7, 4, 1, 2),
        ((4, 2, 1, 1), 6, 4, 1, 2), ((8, 2, 1), 6, 3, 2, 2),
        ((5, 3, 2), 5, 3, 2, 2), ((11, 1, 1), 7, 3, 3, 2), ((13, 1, 1), 7, 2, 3, 1),
    ]
    print("total states, entries, oversized, high", tuple(map(sum, zip(*(check(*row) for row in rows)))))
