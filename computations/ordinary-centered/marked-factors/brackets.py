"""Direct restriction of determinant products from quaternary quartics to ternary cubics."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cubic-projection"))
from quotient import rank, P

rng = Random(247225)


def standard(d, c, weights):
    # Semistandard rectangle as successive horizontal strips.
    def strips(i, shape, rows):
        if i == len(weights):
            assert shape == (c,)*d
            yield tuple(zip(*rows))
            return
        for new in product(*(range(x, limit+1) for x, limit in zip(shape, (c,)+shape))):
            if sum(new)-sum(shape) != weights[i]:
                continue
            if sum(x < c for x in new) > len(weights)-1-i:
                continue
            more = tuple(u+(i,)*(a-b) for u, a, b in zip(rows, new, shape))
            yield from strips(i+1, new, more)
    yield from strips(0, (0,)*d, ((),)*d)


def restrict(t, k, z):
    # Put u_i + t_i*z in each quartic, i < k. Extract the squarefree
    # coefficient in all t_i. The harmless factor 4^k is left in place.
    out = Counter()

    def dfs(j, mask, factors, sign):
        if j == len(t):
            if mask == (1 << k)-1:
                out[tuple(sorted(factors))] += sign
            return
        b = t[j]
        if b[-1] == z:
            dfs(j+1, mask, factors+(b[:-1],), sign)
            return
        for i, x in enumerate(b):
            if x < k and not (mask >> x) & 1:
                dfs(j+1, mask | 1 << x, factors+(b[:i]+b[i+1:],), sign*(-1)**(3-i))
    dfs(0, 0, (), 1)
    return {v: c for v, c in out.items() if c}


def det(x, y, z):
    return sum(x[i]*(y[(i+1) % 3]*z[(i+2) % 3]-y[(i+2) % 3]*z[(i+1) % 3])
               for i in range(3)) % P


def exact_rank(columns):
    # On the chart where the first three old vectors form a basis,
    # GL(3) covariance lets us replace them by the coordinate vectors.
    # Expand the other vectors symbolically over the integers.
    from functools import lru_cache
    from itertools import permutations
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-deficits"))
    from recovery import rank as rational_rank, sign

    @lru_cache(None)
    def expand(word):
        if not word:
            return {(): 1}
        row = Counter()
        for p in permutations(range(3)):
            if any(i < 3 and i != j for i, j in zip(word[0], p)):
                continue
            a = tuple((i, j) for i, j in zip(word[0], p) if i >= 3)
            s = sign(p)
            for v, c in expand(word[1:]).items():
                row[tuple(sorted(a+v))] += s*c
        return {v: c for v, c in row.items() if c}

    def coefficient(col):
        result = Counter()
        for word, x in col.items():
            for v, c in expand(word).items():
                result[v] += x*c
        return result
    return rational_rank(coefficient(col) for col in columns)


def test(k, h, more):
    assert sum(more) == 3*h and (k+h) % 2
    m = k+len(more)
    small = list(standard(3, k+h, (3,)*k+more))
    big = list(standard(4, k+h, (4,)*k+more+(h,)))
    columns = [restrict(t, k, m) for t in big]
    terms = list(set(v for col in columns for v in col))
    rows = []
    for _ in range(len(small)+4):
        A = [tuple(rng.randrange(P) for _ in range(3)) for i in range(m)]
        B = {J: det(*(A[j] for j in J)) for J in combinations(range(m), 3)}
        values = {}
        for v in terms:
            val = 1
            for I in v:
                val = val*B[I] % P
            values[v] = val
        row = {}
        for i, col in enumerate(columns):
            val = sum(c*values[v] for v, c in col.items()) % P
            if val:
                row[i] = val
        rows.append(row)
    size = rank(rows)
    assert size <= min(len(small), len(big))
    if k <= 4:
        assert size == exact_rank(columns)
        method = "symbolic"
    else:
        assert size == len(small)
        method = "full modular minor"
    print("k h aux", k, h, more, "source target rank", len(small), len(big), size, method)
    return size


if __name__ == "__main__":
    for k, h, more in [(2, 1, (3,)), (3, 2, (3, 3)), (3, 2, (2, 2, 2)),
                       (4, 1, (3,)), (4, 1, (2, 1)), (4, 1, (1, 1, 1)),
                       (5, 2, (3, 3)), (6, 1, (3,))]:
        s = test(k, h, more)
        if k == 3 and more == (3, 3):
            assert s == 5
