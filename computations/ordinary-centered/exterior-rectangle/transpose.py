"""Independent weight-space matrices for the two sides of Lemma 2."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations


def partitions(n, cap):
    if not n:
        yield ()
    for x in range(min(n, cap), 0, -1):
        for tail in partitions(n-x, x):
            yield (x,)+tail


def transpose(lam):
    return tuple(sum(x>=i for x in lam) for i in range(1, lam[0]+1))


def sign(w):
    return (-1)**sum(x>y for i, x in enumerate(w) for y in w[i+1:])


def rank(vectors):
    basis = {}
    for raw in vectors:
        v = {i: Fraction(x) for i, x in raw.items() if x}
        while v:
            pivot = min(v)
            val = v[pivot]
            if pivot not in basis:
                basis[pivot] = {i: x/val for i, x in v.items()}
                break
            for i, x in basis[pivot].items():
                v[i] = v.get(i, 0)-val*x
                if not v[i]:
                    del v[i]
    return len(basis)


def action(linears, pairs, twist):
    # Joint output coefficient indexed by removed letter and F derivative.
    out = Counter()
    for index, (i, j, z) in enumerate(pairs):
        tail = pairs[:index]+pairs[index+1:]
        for use, (retained, removed) in enumerate(((i, j), (j, i))):
            for d in set(z):
                h = list(z)
                h.remove(d)
                new = (retained, tuple(h))
                if twist:
                    parity = index+use
                else:
                    if new in linears:
                        continue
                    parity = index+sum(x>new for x in linears)
                row = removed, d, tuple(sorted(linears+(new,))), tail
                out[row] += (-1)**parity*z.count(d)
    return out


def weights(p, n, m, twist):
    degree = n+2*m
    xs = range(degree)
    u = [(i, h) for i in xs for h in combinations_with_replacement(range(p), p)]
    choose_u = combinations_with_replacement if twist else combinations
    choose_pair = combinations if twist else combinations_with_replacement
    v = [(i, j, z) for i, j in choose_pair(xs, 2)
         for z in combinations_with_replacement(range(p), p+1)]
    groups = defaultdict(list)
    for linears in choose_u(u, n):
        for pairs in combinations(v, m):
            w = [0]*degree
            for x, _ in linears:
                w[x] += 1
            for x, y, _ in pairs:
                w[x] += 1
                w[y] += 1
            if sorted(w, reverse=True) != w:
                continue
            groups[tuple(w)].append(action(linears, pairs, twist))
    return {w: (len(cols), len(cols)-rank(cols)) for w, cols in groups.items()}


def schur(weight, lam):
    n = sum(lam)
    shape = lam+(0,)*(n-len(lam))
    result = [0, 0]
    for prm in permutations(range(n)):
        w = tuple(sorted((x+prm[i]-i for i, x in enumerate(shape)), reverse=True))
        if w in weight:
            for j in range(2):
                result[j] += sign(prm)*weight[w][j]
    assert result[0] >= result[1] >= 0
    return tuple(result)


def test(p, n, m):
    before = weights(p, n, m, False)
    after = weights(p, n, m, True)
    count = dims = kernels = 0
    for lam in partitions(n+2*m, n+2*m):
        answer = schur(before, lam)
        assert answer == schur(after, transpose(lam)), (p, n, m, lam, answer)
        count += 1
        dims += answer[0]
        kernels += answer[1]
    print("p", p, "linear", n, "quadratic", m, "labels", count,
          "sum of multiplicities", dims, "in kernels", kernels, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Turn on assertions")
    for args in ((2, 0, 1), (2, 1, 1), (2, 2, 1), (2, 3, 1),
                 (2, 0, 2), (2, 1, 2), (2, 2, 2), (3, 1, 1), (3, 2, 1), (3, 0, 2)):
        test(*args)
