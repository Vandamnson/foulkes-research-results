"""Enumerate the choices of the active edges with fixed block labels."""
from collections import Counter
from itertools import product


def build(h, leaves, cross, redirect):
    U = "u"
    H = ["h"+str(i) for i in range(h)]
    L = ["l"+str(i) for i in range(leaves)]
    p = 2 if redirect else 3
    e = h+cross
    assert e >= redirect and leaves >= p+h
    roots = L[:p]
    assigned = L[p:p+h]
    tail = L[p+h:]
    z = ["z"+str(i) for i in range(e-redirect)]
    E = []
    for x, y in zip(H, assigned):
        E.extend([(x, y)]*2)
    for x, y in zip(H+(["fixed"] if cross else []), z+([U] if redirect else [])):
        E.append((x, y))
    for r in roots:
        if len(tail) % 2:
            v = tail.pop()
            E += [(U, v), (v, r)]
        else:
            E.append((U, r))
    for a, b in zip(tail[::2], tail[1::2]):
        E += [(a, b)]*2
    assert len(E) == 2*h+leaves+cross
    return E, H, L, roots, z


def masks(E, r):
    # Block labels c and (if present) fixed are occupied. When a block
    # with fixed is hit we also allow fixed to have no earlier mark.
    values = {frozenset(): (1, 1)}
    for x, y in E:
        out = {}
        for used, (n, s) in values.items():
            if r in (x, y):
                out[used] = n, s
                continue
            for label, sg in ((x, 1), (y, -1)):
                if label in used or (label == "fixed" and r != "in_hit_block"):
                    continue
                key = used | {label}
                a, b = out.get(key, (0, 0))
                out[key] = a+n, b+sg*s
        values = out
    return values


def test(h, l, cross, redirect):
    E, H, L, roots, z = build(h, l, cross, redirect)
    deg = Counter(x for edge in E for x in edge)
    assert deg["u"] == 3
    hits = 0
    checks = 0
    for r in list(deg)+["in_hit_block", "outside"]:
        for used, (n, s) in masks(E, r).items():
            left = {x: d-int(x in used) for x, d in deg.items() if x != r}
            if cross:
                left.pop("fixed", None)
            if r != "u":
                assert sum(left.values()) >= 18
                assert sum(v >= 2 for v in left.values()) > h
            elif all(d <= 2 for d in left.values()) and sum(v == 2 for v in left.values()) <= h:
                assert abs(s) == n and n > 0
                assert {v for v in left if left[v] == 2} == set(H)
                assert {v for v in left if left[v] == 1} == set(L)
                assert {v for v in left if left[v] == 0} == set(z)
                assert {v for v in left if v not in used} == set(roots)
                hits += 1
            checks += 1
    assert hits == 1
    return checks


if __name__ == "__main__":
    for h in range(6):
        total = sum(test(h, q-2*h, 0, r)
                    for q in range(18, 22) for r in range(1+int(h != 0)))
        print("extra repeated neighbors", h, "masks", total)
    print("fixed-label tests", sum(test(0, l, 1, r) for l, r in product([18, 19, 20, 21], [0, 1])))
