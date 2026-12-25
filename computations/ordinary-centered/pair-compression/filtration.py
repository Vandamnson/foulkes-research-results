"""Characters of low pair degrees and the fourth-power bound in Pairs (3)."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations
from math import prod
from fractions import Fraction as Q


def inv(w):
    return (-1)**sum(x > y for j, x in enumerate(w) for y in w[j+1:])


def rank(columns):
    tab = {}
    for w in columns:
        v = {m: Q(c) for m, c in w.items() if c}
        while v:
            m = min(v)
            if m not in tab:
                tab[m] = {t: c/v[m] for t, c in v.items()}
                break
            z = v[m]
            for t, c in tab[m].items():
                v[t] = v.get(t, 0)-z*c
                if not v[t]:
                    del v[t]
    return len(tab)


def character(d, w):
    signs = [(p, inv(p)) for p in permutations(range(d))]
    out = Counter()
    dim = 0
    for t in w:
        if tuple(sorted(t, reverse=True)) != t:
            continue
        m = sum(sg*w[tuple(x+p[i]-i for i, x in enumerate(t))] for p, sg in signs)
        assert m >= 0
        if m:
            out[t] = m
            dim += m*prod(Q(t[i]-t[j]+j-i, j-i) for i, j in combinations(range(d), 2))
    assert dim == sum(w.values())
    return out


def weights(mon, d):
    c = Counter(i for a, v in mon for i in v)
    return tuple(c[i] for i in range(d))


def free(d, p, A, n):
    alphabet = [(a, v) for v in combinations(range(d), p) for a in range(A)]
    for mon in combinations_with_replacement(alphabet, n):
        yield tuple(sorted(mon))


def gen(A):
    for a in range(A):
        yield [(a, a, 1)]
    for h in range(1, 2*A-2):
        for u in range(3):
            yield [(a, h-a, (a+1)**u) for a in range(A) if a < h-a < A]


def quotient(d, A, n):
    w = Counter(weights(mon, d) for mon in free(d, 2, A, n))
    rows = defaultdict(list)
    if n >= 2:
        for rest in free(d, 2, A, n-2):
            for letters in combinations(range(d), 4):
                bet = weights(rest+((0, letters),), d)
                pieces = [(v, tuple(t for t in letters if t not in v))
                          for v in combinations(letters, 2)]
                for eq in gen(A):
                    vec = Counter()
                    for a, b, coeff in eq:
                        for x, y in pieces:
                            key = tuple(sorted(rest+((a, x), (b, y))))
                            vec[key] += coeff*inv(x+y)
                    rows[bet].append(vec)
    image = Counter({wt: rank(seq) for wt, seq in rows.items()})
    assert all(c <= w[k] for k, c in image.items())
    return w, w-image


def check(d, A, n):
    ww = Counter()
    for k in range(n//2+1):
        allw, q = quotient(d, A, n-2*k)
        if k == 0:
            old = character(d, allw)
            olddim, qdim = sum(allw.values()), sum(q.values())
            qrep = character(d, q)
        extra = Counter(weights(mon, d) for mon in free(d, 4, 7*A-9, k))
        for a, u in q.items():
            for b, v in extra.items():
                ww[tuple(x+y for x, y in zip(a, b))] += u*v
    out = character(d, ww)
    assert all(out[w] >= z for w, z in old.items())
    bad = sum(z for w, z in qrep.items() if w[0] < n and sum(w[3:]))
    if (d, A, n) == (4, 8, 2):
        assert bad == 1 and qrep[(1,)*4] == 1
    print("dim colors degree", d, A, n, "old quotient enlarged", olddim, qdim,
          sum(ww.values()), "types", len(old), "outside exact supports", bad)


if __name__ == "__main__":
    for args in [(4, 3, 2), (4, 3, 3), (4, 3, 4), (4, 8, 2),
                 (5, 3, 2), (5, 3, 3), (6, 3, 2)]:
        check(*args)
