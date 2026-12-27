"""Find actual lost multidegrees by integral column elimination on the chart."""
from collections import Counter
from itertools import product
from math import gcd

assert __debug__


def wedges(weight, n, c, after=()):
    if n == 0:
        if not any(weight):
            yield ()
        return
    if sum(weight) > c*n:
        return
    for t in product(*(range(x+1) for x in weight)):
        if t <= after or sum(t) > c:
            continue
        rem = tuple(r-s for r, s in zip(weight, t))
        for u in wedges(rem, n-1, c, t):
            yield (t,) + u


def derivative(word):
    col = Counter()
    for i, x in enumerate(word):
        for j, value in enumerate(x):
            if not value:
                continue
            y = x[:j] + (value-1,) + x[j+1:]
            if y in word:
                continue
            rem = word[:i]+word[i+1:]
            parity = i+sum(t < y for t in rem)
            col[j, tuple(sorted((y,)+rem))] += (-1)**parity*value
    return {k: v for k, v in col.items() if v}


def combine(a, u, b, v):
    w = {k: a*x for k, x in u.items()}
    for k, x in v.items():
        w[k] = w.get(k, 0)-b*x
    return {k: x for k, x in w.items() if x}


def nullspace(words):
    rows = {}
    for i, word in enumerate(words):
        v = derivative(word)
        aux = {i: 1}
        while v:
            k = min(v)
            if k not in rows:
                rows[k] = v, aux
                break
            w, p = rows[k]
            a, b = w[k], v[k]
            v = combine(a, v, b, w)
            aux = combine(a, aux, b, p)
            d = gcd(*aux.values())
            assert all(t % d == 0 for t in v.values())
            if d > 1:
                v = {k: x//d for k, x in v.items()}
                aux = {k: x//d for k, x in aux.items()}
        if not v:
            total = {}
            for i, value in aux.items():
                total = combine(1, total, -value, derivative(words[i]))
            assert not total
            yield aux


def check(a, g, weight):
    c = a+g-1
    # Evaluation at the first coordinate removes the unique constant.
    # Distinct surviving wedges remain distinct.
    lost = [w for w in wedges(weight, a, c)
            if any(w[0]) or max(map(sum, w)) >= a]
    kernels = list(nullspace(lost))
    profiles = {tuple(sorted(map(sum, lost[i][1:]), reverse=True))
                for v in kernels for i in v if not any(lost[i][0])}
    assert bool(kernels) == bool(profiles)
    print("a", a, "gap", g, "weight", weight, "columns", len(lost),
          "kernel", len(kernels), "profiles", len(profiles))
    if profiles:
        top = max(d[0] for d in profiles)
        mins = [min(vals) for vals in zip(*profiles)]
        assert mins[0] >= a
        margins = [min(d[k]+d[k+1]+d[-1]-3*mins[k]+top for d in profiles)
                   for k in range(a-2)]
        assert min(margins) >= 0
        floor = mins[-1]
        assert min(margins) >= floor-1
        print(" cap used", top, "minima", mins, "margins", margins)


if __name__ == "__main__":
    for args in [(3, 1, (3, 3)), (3, 2, (4, 3)), (4, 1, (4, 3)),
                 (4, 1, (4, 3, 3)), (4, 2, (6, 6)), (4, 3, (7, 7)),
                 (5, 1, (6, 5)), (5, 2, (8, 8)), (5, 3, (9, 8)),
                 (7, 4, (39,)), (8, 3, (42,))]:
        check(*args)
