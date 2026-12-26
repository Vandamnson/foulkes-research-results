"""Trace checks on the partial layer X tensor C^t of Planes, Section 3.
Represent unit vectors in the orthonormal monomial basis by sparse dictionaries.
"""
from cmath import exp, pi
from itertools import combinations_with_replacement
from math import sqrt


def test(m, t):
    p = m+t-2
    pure = [tuple(p*int(k == i) for k in range(m)) for i in range(m)]
    mixed = []
    for w in combinations_with_replacement(range(m), p):
        weight = tuple(w.count(i) for i in range(m))
        orb = [weight[i:]+weight[:i] for i in range(m)]
        if weight not in pure and weight == min(orb) and len(set(orb)) == m:
            mixed.append([{u: 1} for u in orb])
    fourier = [{u: exp(2j*pi*i*j/m)/sqrt(m) for j, u in enumerate(pure)}
               for i in range(m)]

    def attached(xs, i):
        return {(w, i): c for w, c in xs.items()}

    def bell(xs, k, l):
        return {(w, i): c*exp(2j*pi*l*i/t)/sqrt(t)
                for i in range(t) for w, c in xs[(i+k)%t].items()}

    def inspect(vecs):
        entries = {}
        gram = {}
        for l, v in enumerate(vecs):
            for key, c in v.items():
                entries.setdefault(key, []).append((l, c))
        for vals in entries.values():
            for l, c in vals:
                for k, e in vals:
                    gram[l, k] = gram.get((l, k), 0)+c*e.conjugate()
        assert all(abs(gram.get((l, l), 0)-1) < 1e-10 for l in range(len(vecs)))
        assert all(abs(c) < 1e-10 for (k, l), c in gram.items() if k != l)
        first = [[0j]*m for _ in range(m)]
        last = [[0j]*t for _ in range(t)]
        for v in vecs:
            for (w, h), c in v.items():
                for i, a in enumerate(w):
                    if a:
                        first[i][i] += a*abs(c)**2
                        for j in range(m):
                            if j == i:
                                continue
                            y = list(w)
                            y[i] -= 1
                            y[j] += 1
                            first[i][j] += c*sqrt(a*y[j])*v.get((tuple(y), h), 0).conjugate()
                for k in range(t):
                    last[h][k] += c*v.get((w, k), 0).conjugate()
        for mat, deg in [(first, p), (last, 1)]:
            for i, row in enumerate(mat):
                for j, c in enumerate(row):
                    assert abs(c-deg*len(vecs)/len(mat)*int(i == j)) < 1e-9

    from math import comb
    top = t*comb(p+m-1, m-1)//2
    cases = set(range(1, min(60, top)+1)) | set(range(max(1, top-6), top+1))
    for size in sorted(cases):
        if m == 2:
            xs = [{(i, t-i): 1} for i in range(1, t)]+fourier[:1]
            vecs = [bell(xs, j//t, j%t) for j in range(size)]
        else:
            a, b = divmod(size, t)
            u, v = divmod(a, m)
            vecs = [attached(w, i) for orb in mixed[:u] for w in orb for i in range(t)]
            if t <= m:
                vecs += [bell(fourier[:t], 0, j) for j in range(b)]
                for i in range(t):
                    vecs += [attached(fourier[(i+j+1)%m], i) for j in range(v)]
            else:
                count, rem = divmod(t-1, m)
                xs = [x for orb in mixed[u:u+count] for x in orb]+fourier[:rem+1]
                vecs += [bell(xs, j//t, j%t) for j in range(v*t+b)]
        assert len(vecs) == size
        inspect(vecs)
    print("m t", m, t, "heights checked", len(cases), "through", top)


if __name__ == "__main__":
    for m, t in [(2, 3), (2, 6), (3, 2), (3, 3), (3, 5), (4, 2), (4, 5), (5, 3)]:
        test(m, t)
