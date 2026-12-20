"""Rational calculation of the local test in the three-donor starting degree."""
from collections import Counter
from fractions import Fraction as Q
from staircase import add, sub, powers, words, balanced


def rank(cols):
    pivots = {}
    for col in cols:
        v = {k: Q(x) for k, x in col.items() if x}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = {k: x/v[i] for k, x in v.items()}
                break
            c = v[i]
            for j, y in pivots[i].items():
                v[j] = v.get(j, 0)-c*y
                if not v[j]:
                    del v[j]
    return len(pivots)


def test(t):
    k = len(t)
    wt = balanced(sum(t)+k, k+1)
    H = list(words((k,)+t, wt))
    lifts = list(words(tuple(b+1 for b in t), wt))
    units = powers(len(wt), 1)
    # Each variable is a column of the equations E_i f_i - g and
    # sum grad_i f_i - grad_u g. Retain all gradient components.
    aux = []
    for i in range(k):
        ds = (k-1,)+tuple(v+(j == i) for j, v in enumerate(t))
        for w in words(ds, wt):
            col = Counter()
            for e in units:
                r = w[i+1][e.index(1)]
                if r:
                    tail = w[1:i+1]+(sub(w[i+1], e),)+w[i+2:]
                    col[0, i, add(w[0], e), tail] = r
                    col[1, e, w[0], tail] = r
            aux.append(col)
    main = []
    for w in H:
        col = {(0, i, w[0], w[1:]): -1 for i in range(k)}
        for e in units:
            r = w[0][e.index(1)]
            if r:
                col[1, e, sub(w[0], e), w[1:]] = -r
        main.append(col)
    r0 = rank(aux)
    r1 = rank(aux+main)
    assert len(H)-(r1-r0) == len(lifts)
    print("residual", t, "weight", wt, "marked", len(H), "auxiliary", len(aux),
          "ranks", (r0, r1), "local and lift", len(lifts))


if __name__ == "__main__":
    test((1, 1))
    test((1, 1, 2))
