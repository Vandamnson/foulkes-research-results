"""Compare direct differentiation with the signed complementary formula at each fixed, ordered set of receivers."""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod
from random import Random

rand = Random(371029)


def sign(w):
    return (-1)**sum(x > y for i, x in enumerate(w) for y in w[i+1:])


def falling(n, d):
    assert 0 <= d <= n
    return prod(range(n-d+1, n+1))


def check(a, g, rank, k, recv):
    # Old forms are independent b-th powers. The comparison precedes averaging.
    b = a + g
    n = a - rank
    slots = tuple(range(b))
    old = tuple(i for i in slots if i not in recv)
    detrows = tuple(permutations(range(n)))
    def vec():
        return tuple(rand.randrange(1, 10) for _ in range(a))
    forms = {i: vec() for i in old}
    point = [vec() for _ in slots]
    value = {(i, j): sum(x*y for x, y in zip(forms[i], point[j]))
             for i in old for j in slots}
    def det(cols):
        if len(set(cols)) < n:
            return 0
        return sum(sign(p)*prod(forms[c][r] for c, r in zip(cols, p))
                   for p in detrows)
    omit = tuple(tuple(rand.sample(slots, g+rank)) for _ in range(k))
    e = Counter(i for O in omit for i in O)
    # Directly differentiate the transferred product. Track used linear
    # factors at receiver slots by pairs (receiver, old form).
    direct = {frozenset(): 1}
    for O in omit:
        J = tuple(i for i in slots if i not in O)
        hits = tuple(i for i in J if i in recv)
        stage = Counter()
        for ids in permutations(old, len(hits)):
            pick = dict(zip(hits, ids))
            c = sign(O+J)*det(tuple(pick.get(i, i) for i in J))
            if not c:
                continue
            new = frozenset(pick.items())
            for used, h in direct.items():
                if not (used & new):
                    stage[used | new] += h*c
        direct = stage
    lhs = sum(h*prod(value[i, r] for i in old for r in recv
                     if (r, i) not in used) for used, h in direct.items())
    lhs *= prod(falling(b, g)*falling(a, k-e[i])*value[i, i]**(a-k+e[i])
                for i in old)

    # Independently expand the color rows of the output brackets.
    # The remaining ordered old lists are signed complementary minors.
    marks = {frozenset(): 1}
    for O in omit:
        stage = Counter()
        for start in permutations(range(g+rank), g):
            tail = tuple(i for i in range(g+rank) if i not in start)
            remaining = tuple(O[i] for i in tail)
            if any(i in recv for i in remaining):
                continue
            word = tuple(O[i] for i in start)
            if any(i in recv and i != r for r, i in zip(recv, word)):
                continue
            J = tuple(i for i in old if i not in remaining)
            c = sign(start+tail)*sign(remaining+J)*det(J)
            new = frozenset((r, i) for r, i in zip(recv, word) if i in old)
            for used, h in marks.items():
                if not (used & new):
                    stage[used | new] += h*c
        marks = stage
    rhs = 0
    for used, h in marks.items():
        if not h:
            continue
        d = {i: e[i]-sum((r, i) in used for r in recv) for i in old}
        assert min(d.values()) >= 0 and sum(d.values()) == rank*k
        for i in old:
            missing = tuple(r for r in recv if (r, i) not in used)
            D = b-k+d[i]
            h *= falling(b, k-d[i])
            h *= falling(D, len(missing))*value[i, i]**(D-len(missing))
            h *= prod(value[i, r] for r in missing)
        rhs += h
    orientation = sign(recv+old)**k*(-1)**(g*k-sum(e[r] for r in recv))
    assert lhs == orientation*rhs, (a, g, k, recv, omit, lhs, rhs)
    return bool(lhs), orientation < 0 and bool(lhs)


for a, g, rank in [(3, 3, 2), (4, 2, 2), (4, 3, 2), (4, 3, 3), (5, 3, 2), (5, 3, 3), (5, 3, 4)]:
    total = nz = neg = 0
    for k in range(1, min(a, 3)+1):
        for R in combinations(range(a+g), g):
            for recv in (R, R[::-1]):
                x, y = check(a, g, rank, k, recv)
                total += 1
                nz += x
                neg += y
    assert 0 < neg < nz <= total
    print("a", a, "g", g, "r", rank, "comparisons", total, "nonzero", nz, "negative orientations among nonzero", neg)
