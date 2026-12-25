"""Compressed Casimir traces via tensor words and central projections for n <= 3."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations_with_replacement


def basis(d, p, support):
    for t in combinations_with_replacement(range(d), p):
        if len(set(t)) >= support:
            yield tuple(t.count(i) for i in range(d))


def move(w, k, i, j):
    h = list(w[k])
    coeff = h[j]
    h[i] += 1
    h[j] -= 1
    return w[:k]+(tuple(h),)+w[k+1:], coeff


def casimir(w, d, p):
    # Trace metric: sum E_ij E_ji minus square of total degree divided by d.
    n = len(w)
    out = {w: -Q((n*p)**2, d)}
    for k, h in enumerate(w):
        for j in range(d):
            if not h[j]:
                continue
            for i in range(d):
                t, s = move(w, k, i, j)
                for l in range(n):
                    u, c = move(t, l, j, i)
                    if c:
                        out[u] = out.get(u, 0)+s*c
    return out


def character(shape, pi):
    if len(shape) == 1:
        return 1
    if shape[0] == 1:
        return (-1)**sum(a > b for i, a in enumerate(pi) for b in pi[i+1:])
    assert shape == (2, 1)
    return sum(i == j for i, j in enumerate(pi))-1


def direct(d, p, A, n, shapes):
    # A central projector's scalar cancels in the normalized trace.
    chars = [(pi, [character(shape, pi) for shape in shapes])
             for pi in permutations(range(n))]
    ranks = [0]*len(shapes)
    traces = [0]*len(shapes)
    for w in product(A, repeat=n):
        values = casimir(w, d, p)
        for pi, cs in chars:
            v = tuple(w[i] for i in pi)
            for j, c in enumerate(cs):
                ranks[j] += c*(w == v)
                traces[j] += c*values.get(v, 0)
    return [Q(t, r) for t, r in zip(traces, ranks)]


def formula(d, p, A, shape):
    n, B = sum(shape), len(A)
    # Sum the traces on A of all compressed generator squares, and of leakage.
    inside = -Q(B*p*p, d)
    outside = 0
    for h in A:
        for i, j in product(range(d), repeat=2):
            if not h[j]:
                continue
            v, s = move((h,), 0, i, j)
            t = s*v[0][i]
            if v[0] in A:
                inside += t
            else:
                outside += t
    assert inside+outside == B*(p*p+(d-1)*p-Q(p*p, d))
    c = sum(z*(z+B+1-2*i) for i, z in enumerate(shape, 1))-Q(n*n, B)
    scalar = Q(n*outside, B)
    if B > 1:
        scalar += c*inside/(B*B-1)
    else:
        assert not inside
    assert scalar <= 3*p*(p+d)*n*(1+Q(n, B))
    return scalar


if __name__ == "__main__":
    for d, p, cutoff in [(2, 2, 2), (3, 3, 1), (3, 3, 2),
                         (4, 2, 2), (4, 3, 3), (5, 3, 3)]:
        A = list(basis(d, p, cutoff))
        ans = []
        for n, partitions in [(1, [(1,)]), (2, [(2,), (1, 1)]),
                              (3, [(3,), (2, 1), (1, 1, 1)])]:
            shapes = [s for s in partitions if len(s) <= len(A)]
            values = direct(d, p, A, n, shapes)
            assert values == [formula(d, p, A, s) for s in shapes]
            ans.extend(str(q) for q in values)
        print("d p support B", d, p, cutoff, len(A), "means", *ans)
