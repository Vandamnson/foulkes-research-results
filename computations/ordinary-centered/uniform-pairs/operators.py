"""Exact polynomial checks in free commuting and exterior variables."""
from functools import lru_cache
from itertools import permutations, combinations_with_replacement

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
    gen = (len(rows) % 2, tuple(sorted(pos)), tuple(sorted(rows)))
    return {(gen,): parity(rows)}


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


def correct(f, v, z):
    # d R_z^2 times the rational operator.
    R = site((z,)*(d-1), ())
    pivot = site((z,)*d, (v,))
    add = [(times(R, R, f), d)]
    for i in range(d+1):
        k = der(f, 'K', i, v)
        if not k:
            continue
        t = site((z,)*(d-1)+(i,), (v,))
        a = site((z,)*(d-2)+(i,), ())
        add.extend([(times(R, t, k), -d), (times(a, pivot, k), d-1)])
    return combine(add)


def joint(f, rows, shear=False):
    for v in rows:
        for x in range(d+1):
            assert not der(f, 'K', x, v)
    if shear:
        for x in range(d):
            assert not der(f, 'A', x)


def wedge(f):
    # Local column with one w, d-2 other positions fixed at each vertex.
    # The last position receives the original expression, linear in w.
    cols = list(range(d+1))
    out = []
    for pi in permutations(cols):
        r = f if pi[-1] == w else der(f, 'A', pi[-1])
        out.append((times(r, *(site((i,)*(d-2)+(pi[i],), ()) for i in range(d))),
                    parity(pi)))
    return combine(out)


def corrected_pair(pos, a, b):
    return correct(correct(site(pos, (a, b)), a, 0), b, 0)


if __name__ == "__main__":
    for size in (3, 4, 5):
        d = w = size
        hit.cache_clear()
        n = kept = 0
        for pos in combinations_with_replacement(range(d), d+1):
            f = corrected_pair(pos, 0, 1)
            joint(f, (0, 1), True)
            assert not combine([(f, 1), (corrected_pair(pos, 1, 0), 1)])
            for mon in f:
                odds = [p for odd, p, rows in mon if odd]
                if odds:
                    assert len(odds) == 2
                    assert max(t.count(0) for t in odds) >= d-1
                else:
                    kept += 1
            n += 1
        assert kept == n
        print("d", d, n, "alternating pairs, harmonicity and fixed pivot checked")
        mixed = count = 0
        for pos in combinations_with_replacement(range(d+1), d+1):
            if pos.count(w) != 1:
                continue
            f = correct(correct(site(pos, (1, 0)), 1, 0), 0, 1)
            joint(f, (0, 1))
            count += 1
            mixed += bool(f)
        print("d", d, count, "mixed pairs in two directions,", mixed, "nonzero")
        if d < 5:
            f = times(site((0,)*(d-2)+(2, 2), (0,)),
                      site((1,)*(d-3)+(0, 2, 2, w), (1, 2)))
            for j in range(3):
                f = correct(f, j, j)
                joint(f, range(j+1))
            assert f and der(f, 'A', 0)
            q = wedge(f)
            joint(q, range(3), True)
            assert q
            print("d", d, "three slots", len(f), "terms, extended column", len(q))

    # Higher products of harmonic pairs vanish in the correction ideal once
    # more than d*2 fixed odd directions would be required, using two rows.
    d = w = 3
    hit.cache_clear()
    base = site((0, 0), ())
    corrections = []
    for pos in [(1,)*4, (2,)*4, (1, 1, 2, 2), (1, 1, 1, 2), (1, 2, 2, 2)]:
        q = corrected_pair(pos, 0, 1)
        correction = combine([(q, 1), (times(base, base, base, base, site(pos, (0, 1))), -d*d)])
        assert correction
        corrections.append(correction)
    # Encode only supports here. If a support repeats an exterior factor the
    # entire polynomial term is zero regardless of its commuting part.
    used = {frozenset()}
    for power in range(1, 2*d+2):
        used = {old | terms for old in used for f in corrections for m in f
                for terms in [frozenset(x for x in m if x[0])] if not old & terms}
        print("power", power, "possible exterior supports", len(used))
        if not used:
            break
    assert not used
