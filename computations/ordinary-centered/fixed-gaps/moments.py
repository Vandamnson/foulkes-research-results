"""Check the divided moment matrices and the source weights of Section 10."""
from itertools import combinations_with_replacement
from math import comb, factorial, prod
from random import Random

assert __debug__
mod = 1000003
rng = Random(927)


def indices(l, t):
    if l == 0:
        yield ()
    else:
        for head in range(t+1):
            for tail in indices(l-1, t-head):
                yield (head,)+tail


def determinant(a):
    a = [list(row) for row in a]
    value = 1
    for i, row in enumerate(a):
        if row[i] % mod == 0:
            pivot = next((k for k in range(i+1, len(a)) if a[k][i] % mod), None)
            if pivot is None:
                return 0
            a[i], a[pivot] = a[pivot], a[i]
            row = a[i]
            value *= -1
        value = (value * row[i]) % mod
        inv = pow(row[i], -1, mod)
        for k in range(i+1, len(a)):
            ratio = inv*a[k][i] % mod
            a[k][i:] = [(x-ratio*y) % mod for x, y in zip(a[k][i:], row[i:])]
    return value


def moment(l, t):
    keys = tuple(indices(l, t))
    assert len(keys) == comb(l+t, l)
    assert all(2*sum(col) == 2*comb(l+t, l+1) for col in zip(*keys))
    labels = tuple(indices(l, 2*t))
    raw = {k: rng.randrange(1, mod) for k in labels}
    def evaluate(point):
        z = {k: v*pow(factorial(sum(k)), -1, mod) % mod for k, v in point.items()}
        return determinant([[z[tuple(x+y for x, y in zip(i, j))] for i in keys] for j in keys])
    base = evaluate(raw)
    assert base
    tests = 0
    for i in range(l):
        for j in range(-1, i):
            # j=-1 means contraction with X, otherwise Y_j d/dY_i.
            scalar = rng.randrange(1, mod)
            shifted = {}
            for k in labels:
                terms = 0
                for s in range(k[i]+1):
                    a = list(k)
                    a[i] -= s
                    coeff = comb(k[i], s)
                    if j < 0:
                        coeff *= factorial(sum(k))//factorial(sum(k)-s)
                    else:
                        a[j] += s
                    terms += coeff * pow(scalar, s, mod)*raw[tuple(a)]
                shifted[k] = terms % mod
            assert evaluate(shifted) == base
            tests += 1
    print("letters, cutoff, matrix size, translations", l, t, len(keys), tests)


def costs():
    count = 0
    for h in range(1, 7):
        N = comb(2*h+1, h)
        for q in range(1, 7):
            for offset in range(0, 60, 2):
                b = 8*(h+1)*N + 2*(40+q) + offset
                for length in range(6):
                    for tail in combinations_with_replacement(range(1, 6), length):
                        d = tuple(reversed(tail))+(0,)
                        r, s = divmod(b//2-d[0], N)
                        mult = [(h, 2*N, N*r, r), (h, 2, (h+1)*s, s)]
                        for j in range(1, length+1):
                            copies = d[j-1]-d[j]
                            mult.append((h+j, 2, (h+j+1)*copies, copies))
                        rows = tuple(sum(width*num for l, width, _, num in mult if l >= i)
                                     for i in range(1, h+length+1))
                        assert rows == (b,)*h + tuple(2*i for i in d[:-1])
                        assert sum(v for _, _, v, _ in mult) <= b-q
                        count += 1
    print("source weight and count checks", count)


if __name__ == "__main__":
    for l, t in [(1, 2), (2, 3), (3, 4), (4, 5), (7, 1)]:
        moment(l, t)
    costs()
