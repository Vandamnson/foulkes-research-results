"""Direct injection sum versus the compressed formula of Proof.md, section 4."""
from itertools import permutations, combinations, product
from fractions import Fraction as Q
from math import prod, perm

def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))

def sub(x, y):
    return tuple((a - b for a, b in zip(x, y)))

def det(M):
    s = len(M)
    if s == 1:
        return M[0][0]
    if s == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    a, b, c = M
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])

def test(s):
    u = s + 1
    m = s + u + 1
    n = m - s
    L = 2
    zero = (0,) * u
    y = [zero] + [tuple((int(j == i) for j in range(u))) for i in range(u)]
    y += [tuple((((19 if s == 1 else 17) * (j + 1) + 33 * i * i + 4 * i * j) % 7 - 2 for j in range(u))) for i in range(s)]
    z = []
    for i in range(s):
        h = y[u + 1 + i]
        z.append((sum(h) - 1,) + tuple((-t for t in h)) + tuple((int(i == j) for j in range(s))))
    assert all((sum(row) == 0 and all((dot(row, col) == 0 for col in zip(*y))) for row in z))
    zz = list(zip(*z))
    fs = [(0, 0), (0, 1), (1, 2)][:s]

    def F(pairs):
        return det([[x[i] * v[j] + x[j] * v[i] for i, j in fs] for x, v in pairs])

    def ell(pairmaker):
        return sum((c * F(pairmaker(I)) for I, c in marks))
    marks = [(I, det([zz[i] for i in I])) for I in permutations(range(m), s)]
    marks = [(I, c) for I, c in marks if c != 0]
    # Apply the unnormalized symmetrizer on a single leg in each selected pair.
    proj = {}
    for k in range(s + 1):
        proj[k] = sum((ell(lambda I: [(y[I[pi[i] if i < k else i]], y[I[i]]) for i in range(s)]) for pi in permutations(range(k))))
    assert proj[0] != 0
    ct = 0
    vals = set()
    for pattern in product([(0, 0), (0, 1), (1, 1), (0, 2), (1, 2)], repeat=s):
        A, c = zip(*pattern)
        # Sum over all injections of two ordered anchors off the marks.
        actual = 0
        for I, coeff in marks:
            rest = list(set(range(m)) - set(I))
            for anchors in permutations(rest, L):
                pairs = [(sub(y[b], y[anchors[A[i]]]) if c[i] else y[b], sub(y[b], y[anchors[A[i]]]) if c[i] == 2 else y[b]) for i, b in enumerate(I)]
                actual += coeff * F(pairs)
        actual = Q(actual, perm(n, L))
        # Evaluate the inclusion-exclusion expression independently.
        prediction = Q(0)
        for k in range(s + 1):
            for S in combinations(range(s), k):
                ax = {A[i] for i in S}
                if len(ax) != k:
                    continue
                b = sum((A[i] not in ax and c[i] == 2 for i in range(s)))
                prediction += Q(proj[k] * prod((c[i] for i in S)), perm(n, k)) * Q(n - k - b, n - k)
        assert prediction == actual, (s, pattern, actual, prediction)
        ct += 1
        vals.add(actual)
    print('s', s, 'patterns', ct, 'distinct answers', len(vals), 'base', proj)
for s in (1, 2, 3):
    test(s)
