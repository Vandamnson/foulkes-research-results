"""Labeled incidence, pointed restrictions and the two annihilator tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial
from eliminate import dot, null, rank


def partitions(labels, n):
    if not labels:
        yield ()
        return
    for other in combinations(labels[1:], n-1):
        block = (labels[0],) + other
        rest = tuple(i for i in labels if i not in block)
        for tail in partitions(rest, n):
            yield (block,) + tail


def mates(x):
    choices = [list(permutations(row)) for row in x[1:]]
    for cols in product(*choices):
        yield tuple(sorted(tuple(sorted(z)) for z in zip(x[0], *cols)))


def attach(p, z):
    for perm in permutations(p):
        yield tuple(sorted(tuple(sorted(row+(i,))) for i, row in zip(perm, z)))


def table(x, base, mark=None):
    b = tuple(frozenset(c) for c in base)
    mat = tuple(tuple(len(c.intersection(r)) for c in b) for r in x)
    cols = [i for i in range(len(b)) if i != mark]
    head = () if mark is None else (mark,)
    return min(tuple(sorted(tuple(r[i] for i in head+q) for r in mat))
               for q in permutations(cols))


def count(keys, order):
    c = Counter(keys)
    assert not set(c).difference(order)
    return [c[t] for t in order]


def run(a):
    m = a*a
    p = tuple(range(m, m+a))
    e = tuple(tuple(range(i, i+a)) for i in range(0, m, a))
    z0 = e + (p,)
    square = list(partitions(tuple(range(m)), a))
    inputs = list(partitions(tuple(range(m+a)), a+1))
    key = {z: table(z, e) for z in square}
    reps = {t: z for z, t in key.items()}
    orbits = sorted(reps)
    h = len(orbits)
    idx = {x: table(x, z0, a) for x in inputs}
    pointed = {t: x for x, t in idx.items()}
    names = sorted(pointed)
    k = len(names)
    ni = {t: i for i, t in enumerate(names)}
    size = Counter(key.values())
    weight = [size[t] for t in orbits]
    # Gamma averaging, before dividing by a+1.
    marking = [count([table(x, z0, j) for j in range(a+1)], names)
               for x in pointed.values()]
    assert all(sum(r) == a+1 for r in marking)
    # All rows of C_+^* on invariant functions, one per pointed orbit in Z.
    targets = {table(z, z0, a): z for z in partitions(tuple(range(m+a)), a)}
    summation = [count([idx[x] for x in mates(z)], names) for z in targets.values()]
    assert all(sum(r) == factorial(a)**a for r in summation)
    # E maps a square basis vector to disjoint basis vectors indexed by bijections.
    restriction = []
    for t in orbits:
        z = reps[t]
        j = ni[idx[next(attach(p, z))]]
        row = count([idx[x] for x in attach(p, z)], names)
        assert row[j] == factorial(a)
        restriction.append(row)
    ep = {x for z in mates(e) for x in attach(p, z)}
    assert ep == set(mates(z0))
    # Independent calculation of C on the left and on the right of an orbital.
    left = [count((key[z] for z in mates(reps[t])), orbits) for t in orbits]
    right = [count((table(reps[t], z) for z in mates(e)), orbits) for t in orbits]
    assert rank(left) == rank(right) == h
    # Actual F has dimension zero at these small orders.
    assert not null(marking+summation, k)
    print("order", a, "square", len(square), "input", len(inputs),
          "orbit counts", (h, k, len(targets)), "pointed kernel", k-rank(summation))

    # An independent check without passing to a quotient. Exchange forces
    # the square vector to be a scalar multiple of the transversal vector.
    def pointed_values(v):
        return [v[orbits.index(tuple(sorted(r[1:] for r in t)))]
                if all(r[0] == 1 for r in t) else 0 for t in names]

    c = [int(t == ((1,)*a,)*a) for t in orbits]
    assert sum(pointed_values(c)[idx_i] for idx_i in range(k)) == 1
    assert all(len({pointed_values(c)[j] for j, v in enumerate(r) if v})
               == 1 for r in marking)
    exact = null(marking, k)
    def restrict(f):
        return [dot(f, row) for row in restriction]
    def pair(f):
        return [x*y for x, y in zip(weight, restrict(f))]
    assert rank([pair(f) for f in exact]) == h-1
    assert all(not dot(c, pair(f)) for f in exact)
    for i, t in enumerate(orbits):
        vals = pointed_values([int(i == j) for j in range(h)])
        expected = Counter(idx[x] for x in inputs if vals[ni[idx[x]]])
        from_e = Counter(idx[x] for z in square if key[z] == t for x in attach(p, z))
        assert expected == from_e
    # Synthetic tests. Alter the common image at the square to the line of
    # constants, and at the next degree take its products, or a larger space.
    # The altered C is the all-ones matrix. This is not a Foulkes computation.
    sums = []
    for q in combinations(range(m+a), a):
        hits = (idx[x] for x in inputs if all(len(set(r).intersection(q)) == 1 for r in x))
        sums.append(count(hits, names))
    sums = sorted(set(map(tuple, sums)))
    assert all(sum(r) == factorial(a)*len(square) for r in sums)
    for mode, constraints in (("constant line and products", sums),
                              ("constant line and full next space", [[int(i == j) for j in range(k)] for i in range(k)])):
        fspace = null(marking+constraints, k)
        obs = [restrict(f) for f in fspace]
        assert all(not dot(weight, g) for g in obs)
        # Independent primal exchange matrix, calculated by orthogonal
        # projection modulo the common image in the pointed orbit basis.
        w = count(idx.values(), names)
        qcols = [[Q(x, y) for x, y in zip(r, w)] for r in constraints]
        def errors(v):
            u = pointed_values(v)
            return [(a+1)*u[ni[t]]-dot(r, u) for t, r in zip(pointed, marking)]
        # Restore the order of the pointed orbit basis.
        def col(v):
            dct = dict(zip(pointed, errors(v)))
            return [dct[t] for t in names]
        cols = [col([int(i == j) for j in range(h)]) for i in range(h)]
        assert rank(cols+qcols)-rank(qcols) == rank(obs)
        eye = [int(t == key[e]) for t in orbits]
        assert (rank(qcols+[col(eye)]) == rank(qcols)) == all(not dot(eye, pair(f)) for f in fspace)
        # The original transversal operator still solves exact exchange
        # in the modified tests. Full rank on the fixed subspace implies
        # invertibility: the equivariant right inverse is specified on e.
        assert not any(col(c))
        ok = all(not dot(eye, pair(f)) for f in fspace)
        if a == 3 and mode == "constant line and products":
            assert (len(fspace), rank(obs), ok) == (6, 3, False)
        print(" ", mode, "F", len(fspace), "O", rank(obs),
              "identity works", ok, "invertible solution", True)
    print("  exact exchange dimension 1, E C e = C+ z0 on", len(ep), "partners")


if __name__ == "__main__":
    for n in (2, 3):
        run(n)
