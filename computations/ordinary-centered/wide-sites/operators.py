"""Exact polynomial checks in free commuting and exterior variables."""
from functools import lru_cache
from itertools import permutations, product, combinations_with_replacement

one = {(): 1}


def combine(parts):
    ans = {}
    for p, c in parts:
        for m, v in p.items():
            ans[m] = ans.get(m, 0)+c*v
    return {m: v for m, v in ans.items() if v}


def times(*ps):
    out = one
    for p in ps:
        new = {}
        for a, u in out.items():
            for b, v in p.items():
                m = tuple(sorted(a+b))
                if any(x[0] and x == y for x, y in zip(m, m[1:])):
                    continue
                sign = (-1)**sum(x[0]*y[0] for x in a for y in b if x > y)
                new[m] = new.get(m, 0)+sign*u*v
        out = {m: v for m, v in new.items() if v}
    return out


def parity(seq):
    return (-1)**sum(x > y for i, x in enumerate(seq) for y in seq[i+1:])


def site(pos, rows):
    assert len(pos) == d-1+len(rows)
    if len(set(rows)) < len(rows):
        return {}
    gen = (1-len(rows) % 2, tuple(sorted(pos)), tuple(sorted(rows)))
    return {(gen,): parity(rows)}


def gen(p):
    return next(iter(p))[0]


@lru_cache(None)
def hit(x, op, a, b):
    odd, pos, rows = x
    if op == 'A':
        if w not in pos:
            return {}
        t = list(pos)
        t.remove(w)
        return combine([(site(t+[a], rows), pos.count(w))])
    if b not in rows:
        return {}
    h = rows.index(b)
    if op == 'D':
        return site(pos, rows[:h]+(a,)+rows[h+1:])
    assert op == 'K'
    if a not in pos:
        return {}
    t = list(pos)
    t.remove(a)
    return combine([(site(t, rows[:h]+rows[h+1:]), pos.count(a)*(-1)**h)])


def der(f, op, a, b=-1):
    def terms():
        for m, v in f.items():
            sign = 1
            for i, x in enumerate(m):
                y = hit(x, op, a, b)
                if y:
                    yield times({m[:i]: 1}, y, {m[i+1:]: 1}), v*sign
                if op == 'K' and x[0]:
                    sign = -sign
    return combine(terms())


def det(M):
    return combine((times(*(row[j] for row, j in zip(M, pi))), parity(pi))
                   for pi in permutations(range(len(M))))


def quotient(f):
    return {m: x for m, x in f.items() if not reserved.intersection(m)}


def clear(f, entries, ops):
    # entries transform by the matrix of the indicated derivations
    mat = [[der(p, *op) for op in ops] for p in entries]
    parts = [(times(det(mat), f), 1)]
    for j, op in enumerate(ops):
        replace = [[p if j == l else v for l, v in enumerate(row)]
                   for row, p in zip(mat, entries)]
        parts.append((times(det(replace), der(f, *op)), -1))
    return combine(parts)


def later(f, v, z):
    u = site((z,)*d, (0,))
    q = site((z,)*(d+1), (v, 0))
    parts = [(times(u, u, f), d+1)]
    for i in range(d+1):
        k = der(f, 'K', i, v)
        x = site((z,)*d+(i,), (v, 0))
        y = site((z,)*(d-1)+(i,), (0,))
        parts += [(times(u, x, k), -d-1), (times(y, q, k), d)]
    return combine(parts)


def check(f, ops, full=False):
    assert f
    for op in ops:
        out = der(f, *op)
        assert not (out if full else quotient(out)), op


def setup(size):
    global d, w, reserved, theta, qlist, cfirst, bfirst, asys
    hit.cache_clear()
    d = w = size
    theta = [site((h,)*(d-1), ()) for h in range(d)]
    qlist = [site((h,)*d+(i,), (0, 1)) for h, i in product(range(d), repeat=2)]
    reserved = set(map(gen, theta+qlist))
    cfirst = [('K', w, i) for i in range(2)]
    bfirst = [('K', x, i) for x, i in product(range(d), range(2))]
    asys = [('A', i) for i in range(d)]


def project(f, vs):
    ops = []
    for z, v in enumerate(vs):
        f = later(f, v, z)
        ops += [('K', i, v) for i in range(d+1)]
        check(f, ops, True)
    for v in vs:
        new = [('D', j, v) for j in range(2)]
        f = clear(f, [site((i,)*d, (v,)) for i in range(2)], new)
        ops.extend(new)
        check(f, ops)
    return f, ops


def last(f, ops):
    # One extended determinant column with all other positions fixed.
    anchors = [site((i,)*(d-1)+(w,), (0,)) for i in range(d)]
    f = clear(f, anchors, asys)
    ops = ops+asys
    check(f, ops)
    ctr = [site((i,)*d+(w,), (0, 1)) for i in range(2)]
    f = clear(f, ctr, cfirst)
    ops = ops+cfirst
    check(f, ops)
    assert any(der(f, *op) for op in asys)
    print("d", d, "before insertion", len(f), "terms, replacement error killed by reserved ideal")
    return f, ops


setup(2)
f = site((0, 1, 1, w), (0, 1, 2))
f, ops = project(f, [2])
f, ops = last(f, ops)
f = times(*theta, *qlist, f)
check(f, ops, True)
print("after insertion", len(f), "terms")
for op in bfirst:
    f = der(f, *op)
check(f, ops+bfirst, True)
print("after all first-row core contractions", len(f), "terms, joint kernel checked")

setup(3)
f = times(site((0, 1, 1, w), (1, 2)), site((0, 0, 1, 2), (0, 3)))
out, ops = project(f, [2, 3])
print("d", d, "two later rows", len(out), "terms,", len(ops), "operators checked")
f = site((0, 1, 1, w), (1, 2))
f, ops = project(f, [2])
f, ops = last(f, ops)
n = 0
for d0 in (3, 4, 5):
    setup(d0)
    for pos in combinations_with_replacement(range(d+1), d+1):
        f = site(pos, (2, 1))
        q = later(f, 2, 0)
        check(q, [('K', i, 2) for i in range(d+1)], True)
        n += 1
print(n, "single-letter projections checked exactly")
