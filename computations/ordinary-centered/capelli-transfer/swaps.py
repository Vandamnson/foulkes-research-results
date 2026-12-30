"""The negative swap equation in two initial letters, before last-row splitting."""
from collections import defaultdict
from fractions import Fraction


def rank(m):
    # Source bidegree (m+1,m); target (m,m) with one free derivative index.
    rows = defaultdict(lambda: defaultdict(Fraction))
    for p in range(m+2):
        for q in range(m+1):
            for a, c in enumerate((m+1-p, p)):
                if c:
                    rows[a, p-a, q][p, q] += c
                    rows[a, q, p-a][p, q] += c
    pivots = {}
    for v in rows.values():
        while v:
            k = min(v)
            c = Fraction(v[k])
            if k not in pivots:
                pivots[k] = {i: x/c for i, x in v.items()}
                break
            for i, x in pivots[k].items():
                v[i] -= x*c
                if not v[i]:
                    del v[i]
    return len(pivots)


if __name__ == "__main__":
    for m in range(1, 17):
        r = rank(m)
        print(m, r, "of", (m+1)*(m+2))
        assert r == (m+1)*(m+2)
