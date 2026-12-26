"""Binary model for the triangular rank argument after a genuine Casimir projection."""
from fractions import Fraction as Q
from collections import Counter


def step(x, degrees, up):
    y = Counter()
    for mon, c in x.items():
        for j, e in enumerate(mon):
            n = e if up else degrees[j]-e
            if n:
                t = mon[:j]+(e+(-1 if up else 1),)+mon[j+1:]
                y[t] += n*c
    return y


def cas(x, d):
    # H^2+2H+4FE gives eigenvalue j(j+2) at spin j/2.
    y = step(step(x, d, True), d, False)
    out = Counter({m: 4*c for m, c in y.items()})
    for m, c in x.items():
        h = sum(d)-2*sum(m)
        out[m] += h*(h+2)*c
    return out


def project(x, d, cutoff):
    z = Counter()
    for j in range(sum(d)%2, cutoff+1, 2):
        t = x.copy()
        for i in range(sum(d)%2, sum(d)+1, 2):
            if i == j:
                continue
            s = cas(t, d)
            for m, c in t.items():
                s[m] -= i*(i+2)*c
            t = {m: Q(c, (j-i)*(j+i+2)) for m, c in s.items() if c}
        for m, c in t.items():
            z[m] += c
    return {m: c for m, c in z.items() if c}


def rank(cols):
    pivots = {}
    for x in cols:
        while x:
            h = min(x)
            if h not in pivots:
                pivots[h] = {m: v/x[h] for m, v in x.items()}
                break
            y = Counter(x)
            for m, v in pivots[h].items():
                y[m] -= v*x[h]
            x = {m: c for m, c in y.items() if c}
    return len(pivots)


def check(L, u, cutoff, r):
    d = L, L, u
    chosen = range(1, u)
    out = []
    residue, mixed = [], 0
    for h in chosen:
        z = project({(0, L, h): Q(1)}, d, cutoff)
        assert z and project(z, d, cutoff) == z
        assert z != {(0, L, h): Q(1)}
        residue.append({j: c for (a, b, j), c in z.items() if a == 0 and b == L and j in chosen})
        # Delete the two extreme coordinates of the third factor. Project
        # the auxiliary to its lowest line. Multiply the first factor by
        # every degree-r monomial, *without* projecting to its highest line.
        for g in range(r+1):
            col = {(a+g, j): c for (a, b, j), c in z.items() if b == L and j in chosen}
            mixed += int(len(col) > 1)
            out.append(col)
    before, after = rank(residue), rank(out)
    assert before == len(chosen) and after == (r+1)*before and mixed
    print("degrees", L, L, u, "cutoff", cutoff, "remainder", r,
          "test rank", before, "final rank", after, "mixed columns", mixed)


if __name__ == "__main__":
    for L, u, cutoff, r in [(3, 4, 4, 2), (5, 5, 5, 3), (7, 6, 6, 4), (9, 8, 8, 5)]:
        check(L, u, cutoff, r)
