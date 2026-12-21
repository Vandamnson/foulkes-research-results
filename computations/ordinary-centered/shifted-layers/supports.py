"""Construct actual row representatives for reduced versions of Section 7."""
from collections import Counter
from itertools import product

colors = range(8)
q = 4
h = 32*q
E = h//2
H = 64*h


def aux(c, t):
    return 2+t if c < 2 else 2+(c-2+1+t) % 6


def reserves(index):
    c = index//(4*q)
    free = [f for f in range(2, 8) if f != c and all(aux(f, t) != c for t in range(2))]
    assert len(free) >= 3
    return free[:3]


res = [reserves(i) for i in range(h)]
bank = lambda c, half: 2*c+half
labelrows = list(product(colors, range(2)))
rows = 17*h


def plan(kind, c=-1, t=-1, batch=0, length=0, shift=0):
    excluded = aux(c, t) if kind in ("label", "earlier") else -1
    query = Counter()
    loads = Counter()
    forbidden = set()

    def add(f, x, data=False):
        assert f in colors and 0 <= x < h and (f, x) not in forbidden
        (query if data else loads)[f, x] += 1

    def spread(f, n, indices):
        pool = [x for x in indices if (f, x) not in forbidden]
        whole, tail = divmod(n, len(pool))
        for i, x in enumerate(pool):
            if whole or i < tail:
                loads[f, x] += whole+(i < tail)

    active = set()
    if kind == "digit":
        for x in range(length):
            index = 2*q*bank(c, batch//16)+shift+x
            assert index//(2*q) == bank(c, batch//16)
            active.add(index)
            forbidden.update((f, index) for f in res[index])
            add(c, q*batch+x, True)
    for f, typ in labelrows:
        if kind == "digit":
            dest = aux(f, typ)
            if dest == c:
                assert all((f, x) not in forbidden for x in range(h))
                dest = f
            assert dest != c
        elif kind == "label" and (f, typ) == (c, t):
            for x in range(h):
                add(f, x, True)
            continue
        elif f == excluded or (f == c and typ != t):
            dest = aux(f, typ)
        else:
            dest = f
        spread(dest, h, range(h))
    for x in range(h):
        if x not in active:
            dest = next(f for f in res[x] if f not in (c, excluded))
            add(dest, x)
    assert sum(loads.values())+sum(query.values()) == rows
    if kind == "earlier":
        assert c == 0
        assert sum(v for (f, x), v in loads.items() if f in (c, excluded)) == h
        assert all(f != excluded for f, x in loads)
        return max(loads.values())
    dense = int(kind == "label" and c == 0)
    pool = range(h)
    if kind == "digit" and c == 0:
        pool = range(h//2, h) if batch < 16 else range(h//2)
    spread(dense, E, pool)
    if kind == "padding":
        assert max(loads.values()) <= 3
        return max(loads.values())
    # Fill to the largest size in a group with no predecessors.
    spread(int(c == 0), 2*H-rows-E, range(h))
    assert sum(loads.values())+sum(query.values()) == 2*H
    assert not (set(loads) & set(query))
    if kind == "label":
        assert not any(f in (c, excluded) for f, x in loads)
    else:
        assert not any(f == c and x//(h//2) == batch//16 for f, x in loads)
    assert max(loads.values()) < 200
    return max(loads.values())


print("Padding and earlier list peak symbol loads:", plan("padding"),
      *(plan("earlier", 0, t) for t in range(2)))
labels = [plan("label", c, t) for c, t in labelrows]
print("Label fillings and peak load:", len(labels), max(labels))
digits = [plan("digit", c, batch=j, length=m, shift=s)
          for c, j, m, s in product(colors, range(32), range(1, q+1), range(q))]
print("Digit fillings and peak load:", len(digits), max(digits))
