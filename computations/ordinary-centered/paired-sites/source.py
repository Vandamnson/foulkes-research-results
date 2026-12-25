"""Source at three missing rows using two transposed letters and a symmetric series."""
from collections import Counter
from itertools import combinations_with_replacement, permutations
# All calculations use integer coefficients. Pack weight entries in base 128.


def series(n, degree, bound, X, flag):
    # Symmetric powers on the indicated monomials in the positive letters.
    a = [{0: 1}]+[{} for _ in range(n)]
    for key in combinations_with_replacement(X, degree):
        z = sum(key)
        if (z+bound) & flag:
            continue
        for i in range(1, n+1):
            target = a[i]
            for x, c in a[i-1].items():
                y = x+z
                if not (y+bound) & flag:
                    target[y] = target.get(y, 0)+c
    return a


def singles(p, n, h, bound, gap, X, flag):
    # Multiply by the odd single-letter factors and the inverse relation series.
    a = [[{} for _ in range(n+1)] for _ in range(h+1)]
    a[0][:len(p)] = [row.copy() for row in p]
    for key in combinations_with_replacement(X, gap+1):
        z = sum(key)
        if (z+bound) & flag:
            continue
        for j in range(h, 0, -1):
            for i in range(n, 0, -1):
                target = a[j][i]
                for x, c in a[j-1][i-1].items():
                    y = x+z
                    if not (y+bound) & flag:
                        target[y] = target.get(y, 0)+c
    for z in X:
        for j in range(1, h+1):
            for i in range(n+1):
                target = a[j][i]
                for x, c in a[j-1][i].items():
                    y = x+z
                    if c and not (y+bound) & flag:
                        target[y] = target.get(y, 0)-c
    return a


def coefficient(n, core, u, v, gap=2):
    # Nominal two-letter excess type (u,v).
    length = len(core)
    X = [1 << (7*i) for i in range(length)]
    flag = 64*sum(X)
    assert sum(core) == gap*n+u+v and u >= v
    bounds = [z+length-1-i for i, z in enumerate(core)]
    assert min(bounds) >= 0 and max(bounds) < 56
    bias = sum((63-cap)*x for cap, x in zip(bounds, X))
    counts = Counter()
    for pi in permutations(range(length)):
        t = [z-i+pi[i] for i, z in enumerate(core)]
        if min(t) < 0:
            continue
        s = (-1)**sum(x > y for i, x in enumerate(pi) for y in pi[i+1:])
        counts[tuple(sorted(t, reverse=True))] += s
    terms = []
    for t, s in counts.items():
        assert all(x <= cap for x, cap in zip(t, bounds))
        if s:
            terms.append((sum(x*y for x, y in zip(t, X)), s))
    # Left = empty sites and first-letter sites. Right = pairs and second-letter sites.
    left = singles(series(n, gap, bias, X, flag), n, u+1, bias, gap, X, flag)
    pairs = series(min(n, v), gap+2, bias, X, flag)
    value = 0
    for q, start in enumerate(pairs):
        right = singles([start], n-q, v-q, bias, gap, X, flag)
        for shift, sign in ((0, 1), (1, -1)):
            j = v-q-shift
            if j < 0:
                continue
            for i, B in enumerate(right[j]):
                A = left[u-q+shift][n-q-i]
                if not A or not B:
                    continue
                small, big = (A, B) if len(A) <= len(B) else (B, A)
                for t, mult in terms:
                    # Every exponent is below 64. Subtraction with a borrow
                    # cannot match a weight whose every exponent is below 64.
                    value += sign*mult*sum(c*big.get(t-x, 0) for x, c in small.items() if c)
    return value


if __name__ == "__main__":
    from ordinary import mixed, symmetric, reductions
    for n, core, u, v in ((6, (7, 5, 4, 0), 2, 2), (7, (7, 6, 5, 1), 3, 2),
                          (6, (6, 6, 4, 0), 2, 2), (7, (8, 6, 5, 1), 3, 3),
                          (7, (9, 5, 4, 1), 3, 2), (7, (10, 5, 3, 2), 3, 3)):
        ans = coefficient(n, core, u, v)
        z = (2,)*v+(1,)*(u-v)
        alt = mixed(n, core, z, 2)
        assert n >= 4+u and ans == alt >= 0
        print("n", n, "positive", core, "transpose", u, v, "mixed and transposed", ans)
        symmetric.cache_clear()
        reductions.cache_clear()
    # Outside the harmonic range this coefficient can be virtual.
    assert coefficient(5, (7, 5, 2, 1), 3, 2) == mixed(5, (7, 5, 2, 1), (2, 2, 1), 2) == -1
    print("outside the row-count range, n=5 < 4+3, virtual value -1")
    for a, g, E in [(15, 1, 0), (19, 1, 2)]:
        c = a+g+2
        h = (a+3*(g+2)+E)//2
        assert c % 2 == 0 and a-3-h >= int(E > 0)
        assert 2*a+2*h == 3*c+E
        S = coefficient(a, (c, c, c, E), h, h)
        assert S > 0
        print("family a g E h", a, g, E, h, "S", S)
    T = coefficient(16, (18,)*4, 12, 12, 3)
    assert T == 1431
    print("a=15 b=16 target", T)
