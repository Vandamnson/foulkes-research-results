"""Exact ranks for centered lifts on three to five sites and small capped complexes."""
from collections import Counter, defaultdict
from math import gcd
from functools import lru_cache


@lru_cache(None)
def basis(n, total, y, low, high, cap):
    if not n:
        return ((),) if total == y == 0 else ()
    if y < 0 or y > total or total < n*low or total > n*min(high, cap[0]):
        return ()
    ans = []
    for d in range(low, min(cap[0], total-(n-1)*low, high)+1):
        for k in range(min(d, y)+1):
            pair = (d, k)
            if pair <= cap:
                ans.extend((pair,)+v for v in basis(n-1, total-d, y-k, low, high, pair))
    return tuple(ans)


def vectors(n, total, y, low, high):
    return basis(n, total, y, low, high, (high, high))


def derivative(mon, low):
    col = {}
    for (d, k), count in Counter(mon).items():
        if d <= low:
            continue
        for i, a in enumerate((d-k, k)):
            if not a:
                continue
            t = list(mon)
            t.remove((d, k))
            t.append((d-1, k-i))
            key = (i, tuple(sorted(t, reverse=True)))
            col[key] = col.get(key, 0) + count*a
    return col


def rank(cols):
    pivots = {}
    for vec in cols:
        v = {k: a for k, a in vec.items() if a}
        while v:
            i = max(v)
            if i not in pivots:
                pivots[i] = v
                break
            v0 = pivots[i]
            a, b = v[i], v0[i]
            g = gcd(a, b)
            a, b = a//g, b//g
            v = {k: b*t for k, t in v.items()}
            for k, c in v0.items():
                v[k] = v.get(k, 0)-a*c
                if not v[k]:
                    del v[k]
            if v:
                h = gcd(*v.values())
                if h > 1:
                    v = {k: c//h for k, c in v.items()}
    return len(pivots)


def group(j, ex, high):
    total = 2*j+ex
    found = 0
    bad = 0
    for y in range(total+1):
        all_terms = vectors(j, total, y, 0, high)
        target = vectors(j, total, y, 2, high)
        others = [v for v in all_terms if v[-1][0] < 2]
        assert len(all_terms) == len(others)+len(target)
        ranks = [rank(derivative(v, 0) for v in b) for b in (all_terms, others)]
        expect = len(target)-rank(derivative(v, 2) for v in target)
        image = len(target)-ranks[0]+ranks[1]
        assert image <= expect
        found += image
        bad += expect-image
    print("group, excess, cap, image, missing", j, ex, high, found, bad, flush=True)
    return bad


def cases():
    for q in range(8, 20, 2):
        for j in range(3, q-3):
            m = q-j
            if q >= 4*(m-2):
                continue
            if 4+(m+j-1)//j < m-1 and 5+(m+j-2)//j < m-1:
                continue
            yield q, j, m


def ops(v, cutoff):
    col = {}
    for (d, k), count in Counter(v).items():
        if not k:
            continue
        t = list(v)
        t.remove((d, k))
        t.append((d, k-1))
        key = (2, tuple(sorted(t, reverse=True)))
        col[key] = col.get(key, 0) + count*k
    for key, a in derivative(v, 2).items():
        if cutoff == 0 or key[1][0][0] > cutoff:
            col[key] = a
    return col


def test(q, j, m, leading=False):
    mon = vectors(j+1, q+j, j, 2, m)
    cutoff = m-(1 if leading else 2)
    small = [v for v in mon if v[0][0] <= cutoff]
    high = [v for v in mon if v[0][0] > cutoff]
    def r(w, t):
        return rank(ops(v, t) for v in w)
    a, b, c = r(mon, 0), r(small, 0), r(high, cutoff)
    print(q, j, m, cutoff, len(mon), len(high), a, b, c, a-b-c, flush=True)
    return a-b-c


if __name__ == "__main__":
    for j in range(3, 6):
        for ex in range(2):
            assert not group(j, ex, 4+ex)
    print("q j m cutoff total prescribed r_full r_small r_prescribed deficiency")
    failures = []
    cases_total = 0
    for q, j, m in cases():
        cases_total += 1
        missing = test(q, j, m)
        if missing:
            failures.append((q, j, m, missing))
            assert not test(q, j, m, True)
    assert cases_total == 13
    assert failures == [(8, 3, 5, 1), (10, 5, 5, 1)]
