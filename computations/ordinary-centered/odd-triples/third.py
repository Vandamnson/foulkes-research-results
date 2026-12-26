"""Check the cleared third replacement in a small free site algebra.

Use one core direction, one deficit variable and rows 1 through 5.
In this convention an operator D(i,j) replaces i by j.
"""
from collections import Counter
from itertools import combinations


S = 4
TRIPLE = ((1, 2, 3), 0)
PAIR = ((1, 2), 0)


def odd(site):
    return (len(site[0])+1) % 2


def sortsign(seq):
    return (-1)**sum(x > y for i, x in enumerate(seq) for y in seq[i+1:])


def clean(f):
    return Counter({x: c for x, c in f.items() if c})


def append(out, seq, coef):
    exterior = [x for x in seq if odd(x)]
    if len(exterior) != len(set(exterior)):
        return
    out[tuple(sorted(seq))] += coef*sortsign(exterior)


def mul(x, f):
    out = Counter()
    for mon, c in f.items():
        append(out, (x,)+mon, c)
    return clean(out)


def diff(f, h):
    out = f.copy()
    out.subtract(h)
    return clean(out)


def act(f, name, i=0, j=0):
    out = Counter()
    for mon, c in f.items():
        sign = 1
        for pos, site in enumerate(mon):
            rows, w = site
            coef = sign*c
            if name in ("B", "C") and odd(site):
                sign *= -1
            if name == "A":
                if not w:
                    continue
                new = rows, w-1
                coef *= w
            else:
                if i not in rows:
                    continue
                row = list(rows)
                idx = row.index(i)
                if name == "D":
                    if j in rows:
                        continue
                    row[idx] = j
                    coef *= sortsign(row)
                    new = tuple(sorted(row)), w
                else:
                    del row[idx]
                    coef *= (-1)**idx*(w if name == "C" else S-1+len(rows)-w)
                    if not coef:
                        continue
                    new = tuple(row), w-(name == "C")
            append(out, mon[:pos]+(new,)+mon[pos+1:], coef)
    return clean(out)


def step(f, v):
    return diff(mul(TRIPLE, f), mul(((1, 2, v), 0), act(f, "D", v, 3)))


def test(f):
    v = 4
    y = step(f, v)
    assert not act(y, "D", v, 3)
    assert act(y, "A") == step(act(f, "A"), v)
    for name in ("B", "C"):
        for i in (4, 5):
            bracket = diff(act(y, name, i), step(act(f, name, i), v))
            if (name, i) == ("B", v):
                assert all(PAIR in mon for mon in bracket)
            else:
                assert not bracket
    for name, j in [("C", 0), ("D", 1), ("D", 2)]:
        bracket = diff(act(y, name, 3, j), step(act(f, name, 3, j), v))
        expected = mul(((1, 2, v), 0), act(f, name, v, j))
        assert not diff(bracket, Counter({x: -c for x, c in expected.items()}))
    both = step(y, 5)
    assert both == step(step(f, 5), 4)
    assert not act(both, "D", 4, 3) and not act(both, "D", 5, 3)
    without = Counter({x: c for x, c in both.items()
                       if not any(((1, 2, i), 0) in x for i in (4, 5))})
    assert without == mul(TRIPLE, mul(TRIPLE, f))
    for mon in both:
        row = [sum(i in t for t, w in mon) for i in range(1, 6)]
        deg = [sum(i in t for t, w in next(iter(f))) for i in range(1, 6)]
        assert row == [deg[i]+2*(i < 3) for i in range(5)]
    return len(both)


if __name__ == "__main__":
    def sites(v):
        return [(p+(v,), j) for size in range(4)
                for p in combinations((1, 2, 3), size) for j in range(3)
                if (p, j) != ((1, 2), 0)]
    counts = Counter()
    for x in sites(4):
        for y in sites(5):
            for z in [(), (((1, 3), 0),), (((1, 2, 3), 1),)]:
                mon = tuple(sorted((x, y)+z))
                counts[test(Counter({mon: 1}))] += 1
    print("two formal names, one core direction, tested inputs", sum(counts.values()))
    print("output support counts", sorted(counts.items()))
