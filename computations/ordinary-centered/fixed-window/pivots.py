"""Check symmetric derivatives and the two-column ranks over Q."""
from collections import Counter
from fractions import Fraction


def rank(rows):
    pivots = {}
    for row in rows:
        r = {k: Fraction(v) for k, v in row.items() if v}
        while r:
            p = min(r)
            if p not in pivots:
                pivots[p] = r
                break
            c = r[p]/pivots[p][p]
            for key, x in pivots[p].items():
                r[key] = r.get(key, 0)-c*x
                if not r[key]:
                    del r[key]
    return len(pivots)


def deriv(form, i):
    d = Counter()
    for word in form:
        if i in word:
            a = list(word)
            a.remove(i)
            d[tuple(a)] += word.count(i)
    return d


def test(f):
    forms = [[(i,)*3 for i in range(f)],
             [tuple(sorted((i, i, (i+1) % f))) for i in range(f)]]
    assert rank([deriv(q, i) for q in forms for i in range(f)]) == 2*f
    assert rank([{(j, k): x for j, q in enumerate(forms)
                  for k, x in deriv(q, i).items()} for i in range(f)]) == f
    assert rank([Counter(tuple(sorted((i,)+w)) for w in forms[0])
                 for i in range(f)]) == f
    assert rank([Counter(w) for w in forms]) == 2
    for deg in (2, 3, 4):
        powers = [(i,)*deg for i in range(f)]
        assert rank([deriv(powers, i) for i in range(f)]) == f
        if f <= 10:
            # Record elementary matrices on the pure-power vector. Scalars
            # are included, so cubics should give the full matrix dimension.
            ops = [{tuple(sorted((i,)+(j,)*(deg-1))): deg}
                   for i in range(f) for j in range(f)]
            assert rank(ops) == (f*f if deg >= 3 else f*(f+1)//2)


def pair_forms(k):
    a = {(i, i+1) for i in range(0, k-1, 2)}
    b = {(0, k-1)} if k % 2 else set()
    rows = [dict() for _ in range(k)]
    for m, form in enumerate((a, b)):
        for x, y in form:
            rows[x][m, y] = 1
            rows[y][m, x] = -1
    assert rank(rows) == k


if __name__ == "__main__":
    for f in range(4, 41):
        test(f)
    print("two cubic derivative ranks, dimensions 4 to 40", 8, "to", 80)
    print("pure power orbit ranks at dimensions 4 to 10 checked")
    for k in range(3, 242):
        pair_forms(k)
    print("contraction on two alternating forms, dimensions 3 to 241 checked")
