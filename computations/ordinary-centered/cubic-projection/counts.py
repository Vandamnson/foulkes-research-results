"""Small ordinary multiplicities, using Newton identities and the mixed character."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product


def ordered(w):
    return tuple(sorted(w, reverse=True))


@lru_cache(None)
def reductions(a, j):
    # All ways to remove j times a monomial, grouped by its degree.
    ways = defaultdict(Counter)
    for w in product(*(range(i//j+1) for i in a)):
        ways[sum(w)][ordered(x-j*y for x, y in zip(a, w))] += 1
    return {k: list(v.items()) for k, v in ways.items()}


@lru_cache(None)
def exterior(n, a, b, g):
    assert sum(a)-sum(b) == g*n
    if n == 0:
        return int(sum(a) == 0)
    if n == 1:
        return 1
    ans = 0
    for j in range(1, n+1):
        left = reductions(a, j)
        right = reductions(b, j)
        sign = (-1)**(j-1)
        for k, A in left.items():
            B = right.get(k-g)
            if not B:
                continue
            for u, s in A:
                for v, t in B:
                    ans += sign*s*t*exterior(n-j, u, v, g)
    assert ans >= 0 and ans % n == 0
    return ans//n


def sign(perm):
    return (-1)**sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])


@lru_cache(None)
def weyl(w):
    terms = Counter()
    for p in permutations(range(len(w))):
        a = tuple(x-i+p[i] for i, x in enumerate(w))
        if min(a, default=0) >= 0:
            terms[ordered(a)] += sign(p)
    return [(a, c) for a, c in terms.items() if c]


def multiply(weights, r, s):
    # Weyl alternation and the relation factor commute by symmetry.
    for i in range(r):
        for j in range(s):
            nxt = weights.copy()
            for (a, b), c in weights.items():
                if a[i] and b[j]:
                    u, v = list(a), list(b)
                    u[i] -= 1
                    v[j] -= 1
                    nxt[tuple(u), tuple(v)] -= c
            weights = nxt
    out = Counter()
    for (a, b), c in weights.items():
        out[ordered(a), ordered(b)] += c
    return [(a, b, c) for (a, b), c in out.items() if c]


def multiplicity(n, y, x, g):
    weights = Counter({(a, b): c*d for a, c in weyl(y) for b, d in weyl(x)})
    terms = multiply(weights, len(y), len(x))
    return sum(c*exterior(n, a, b, g) for a, b, c in terms)


def test(a, b, x, u, v, expected=None):
    assert b % 2 == 1 and sum(x) == 2*b-u-v and len(x) <= a-2
    y = b-v, b-u
    S = multiplicity(a, y, x, 0)
    T = multiplicity(b, (b,)*(b-a)+y, x, b-a)
    assert 0 <= S <= T and (expected is None or expected == S)
    print('a b', a, b, 'excess', x, 'short', (u, v), 'S T', S, T)


if __name__ == '__main__':
    for a, s in ((6, 3), (8, 0), (10, 1)):
        test(a, a+1, (2*a,), 1, 1, s)
    test(4, 5, (6, 3), 1, 0)
    test(6, 7, (8, 4), 1, 1)
    test(5, 7, (14,), 0, 0)
    test(6, 7, (4, 4, 4), 1, 1)
    test(8, 9, (5, 5, 4, 2), 1, 1)
    test(10, 11, (5, 5, 5, 5), 1, 1)
