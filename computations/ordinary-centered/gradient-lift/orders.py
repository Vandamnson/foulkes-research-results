"""Check the criterion for ordered donor degrees in binary spaces."""
from itertools import product
from math import prod
from staircase import balanced, exchange, rank, words
from gradient import null, basis


def defects(t):
    return [j for j in range(2, len(t)+1)
            if t[j-1] >= j and max(t[:j-1]) < j-1]


def sample(t):
    wt = balanced(sum(t)+len(t), 2)
    g = list(words((len(t),)+t, wt))
    F = list(words(tuple(d+1 for d in t), wt))
    r = rank(exchange(v[0], v[1:]) for v in g)
    return len(g)-len(F)-r


def exact(t):
    # Binary, all weights. Alphabet swap pairs complementary weights.
    k = len(t)
    n = k+sum(t)
    total = 0
    for y in range(n//2+1):
        g = basis((k,)+t, y)
        rows = {}
        for j, p in enumerate(g):
            mon = tuple((d-i,i) for d,i in zip((k,)+t,p))
            for key, x in exchange(mon[0], mon[1:]).items():
                rows.setdefault(key,[0]*len(g))[j] = x
        q = len(null(rows.values(), len(g)))
        total += q*(1 if 2*y == n else 2)
    true = prod(d+2 for d in t)
    lower = sum((t[j-1]-j+1)*prod(d+2 for d in t[j:]) for j in defects(t))
    assert total >= true+lower
    assert (total > true) == bool(defects(t))
    print("exact", t, "violations", defects(t), "lift", true,
          "kernel", total, "excess", total-true, "lower bound", lower)


if __name__ == "__main__":
    for k in (2, 3, 4):
        passed = rejected = 0
        for t in product(*(range(max(1,i), k+1) for i in range(k))):
            excess = sample(t)
            if defects(t):
                assert excess > 0
                rejected += 1
            else:
                assert excess == 0
                passed += 1
        print("balanced weights mod 10009, donors", k, "exact cases", passed,
              "positive excess cases", rejected)
    for t in ((1, 1, 3), (1, 2, 3), (1, 1, 2, 4), (1, 1, 3, 3),
              (1, 3, 2, 3), (1, 1, 2, 3, 4), (1, 1, 3, 3, 5)):
        exact(t)
