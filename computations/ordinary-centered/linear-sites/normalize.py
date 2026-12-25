"""Three interacting translations over a Grassmann algebra on six odd letters."""
from itertools import combinations, combinations_with_replacement, product, permutations
from random import Random

rng = Random(205726)
P = 10009
assert all(P % i for i in range(2, 101))
N = 6
ONE = {0: 1}
F = tuple(range(3))
Y = tuple(range(3))  # first two rows and one later row
W = len(F)
products = {}
for i, j in product(range(1 << N), repeat=2):
    if i & j:
        continue
    n = sum((j & ((1 << k)-1)).bit_count() for k in range(N) if i & (1 << k))
    products[i, j] = (-1)**n


def add(x, y, c=1):
    z = x.copy()
    for i, a in y.items():
        z[i] = (z.get(i, 0)+c*a) % P
        if not z[i]:
            del z[i]
    return z


def mul(x, y):
    z = {}
    for i, a in x.items():
        for j, b in y.items():
            if not (i & j):
                z[i | j] = (z.get(i | j, 0)+products[i, j]*a*b) % P
    return {i: a for i, a in z.items() if a}


def random_element(odd):
    masks = [i for i in range(1 << N) if i.bit_count() % 2 == odd]
    return {i: rng.randrange(1, P) for i in rng.sample(masks, 5)}


def initial():
    p = {}
    for i in range(4):
        for I in combinations(Y, i):
            for m in combinations_with_replacement(F+(W,), len(F)-1+i):
                if m.count(W) > 2:
                    continue
                value = random_element((i+1) % 2)
                if W not in m and i == 0:
                    value = {}  # omit the full zero-site factor
                if W not in m and i == 1:
                    if len(F) == 2:
                        value = {0: int(m.count(1) == I[0])}
                    else:
                        value = {0: (int(len(set(m)) == 1), int(m == F), rng.randrange(P))[I[0]]}
                        if I == (2,) and m in ((0, 0, 0), F):
                            value = {}
                    if not value.get(0):
                        value = {}
                p[I, m] = value
    return p


def directions(kind):
    if kind == 'A':
        return F
    return tuple(product(Y, F if kind == 'B' else (W,)))


def shift(p, kind, params):
    p = p.copy()
    if kind == 'A':
        # W -> W + sum_x a_x*x, keeping even nilpotents.
        for x, a in params.items():
            for I, m in sorted(p, key=lambda z: -z[1].count(W)):
                n = m.count(W)
                if n:
                    lower = tuple(sorted(m[:-1]+(x,)))
                    p[I, m] = add(p[I, m], mul(a, p[I, lower]), n)
                if n == 2:
                    lower = tuple(sorted(m[:-2]+(x, x)))
                    p[I, m] = add(p[I, m], mul(mul(a, a), p[I, lower]))
    else:
        # For each removed row, no higher term can use the same row again.
        for (i, x), a in params.items():
            for I, m in p:
                if i in I and x in m:
                    lower = tuple(j for j in I if j != i), m[:m.index(x)]+m[m.index(x)+1:]
                    p[I, m] = add(p[I, m], mul(a, p[lower]), (-1)**I.index(i)*m.count(x))
    return p


def select(p, kind):
    # A triangular order uses first-row pairs before mixed pairs.
    i, w = {'B': (2, 0), 'C': (2, 1), 'A': (1, 1)}[kind]
    rows = sorted((I, m) for I, m in p if len(I) == i and m.count(W) == w
                  and (kind != 'A' or I[0] < (3 if len(F) == 2 else 2)))
    dirs = directions(kind)
    cols = []
    for d in dirs:
        # A single coefficient equal to one extracts that translation
        # column. All these derivatives use only pure linear values.
        q = shift(p, kind, {d: ONE})
        col = [add(q[r], p[r], -1) for r in rows]
        assert all(set(x) <= {0} for x in col)
        cols.append([x.get(0, 0) for x in col])
    mat = [list(a) for a in zip(*cols)]
    pivots = []
    for row, line in zip(rows, mat):
        for j, v, _ in pivots:
            c = line[j]
            line = [(x-c*y) % P for x, y in zip(line, v)]
        j = next((j for j, x in enumerate(line) if x), None)
        if j is not None:
            f = pow(line[j], -1, P)
            pivots.append((j, [f*x % P for x in line], row))
    keys = [r for _, _, r in pivots]
    assert len(keys) == len(dirs)
    return keys, [[v[rows.index(r)] for v in cols] for r in keys]


def solve(A, y):
    A = [row[:] for row in A]
    y = y[:]
    for i in range(len(A)):
        j = next(j for j in range(i, len(A)) if A[j][i])
        A[i], A[j] = A[j], A[i]
        y[i], y[j] = y[j], y[i]
        u = pow(A[i][i], -1, P)
        A[i] = [u*a % P for a in A[i]]
        y[i] = add({}, y[i], u)
        for j in range(len(A)):
            if i != j:
                c = A[j][i]
                A[j] = [(x-c*z) % P for x, z in zip(A[j], A[i])]
                y[j] = add(y[j], y[i], -c)
    return y


def normalized(p, data):
    selected = []
    for kind in 'BAC':
        rows, A = data[kind]
        vals = solve(A, [add({}, p[r], -1) for r in rows])
        p = shift(p, kind, dict(zip(directions(kind), vals)))
        selected += rows
        assert all(not p[r] for r in selected)
    return p


def check(t):
    global F, W
    F, W = tuple(range(t)), t
    print("core dimension", t)
    for rep in range(3):
        p = initial()
        data = {k: select(p, k) for k in 'BAC'}
        normal = normalized(p, data)
        assert normalized(normal, data) == normal
        params = {k: {i: random_element(int(k != 'A')) for i in directions(k)} for k in 'BAC'}
        outputs = {}
        for order in permutations('BAC'):
            q = p
            for k in order:
                q = shift(q, k, params[k])
            assert normalized(q, data) == normal
            outputs[''.join(order)] = q
        diff = [r for r in p if outputs['BAC'][r] != outputs['ABC'][r]]
        assert diff and all(W in m for I, m in diff)
        assert outputs['ABC'] == outputs['CAB'] and outputs['BAC'] == outputs['CBA']
        print("sample", rep, "generators", len(p), "selected B A C",
              tuple(len(data[k][0]) for k in 'BAC'), "order-sensitive", len(diff),
              "all six normalized results equal")


if __name__ == "__main__":
    check(3)
    check(2)
