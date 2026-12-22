"""Check the weight injection and independently compare Schur multiplicities."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import floor, log
from comparison import weyl

assert __debug__


def words(r, i):
    return tuple(combinations_with_replacement(range(r), i))


def multidegree(r, word):
    return tuple(word.count(j) for j in range(r))


def add(u, v):
    return tuple(i+j for i, j in zip(u, v))


@cache
def specialized(word, l, group, I):
    """Evaluate the full symmetric coproduct, with the projections of Lemma 8."""
    result = Counter()
    if len(word) > I or sum(j >= l for j in word) >= 2:
        result[("retained", group, word)] += 1
    if len(word) <= I:
        for dest in product(range(l+1), repeat=len(word)):
            if dest.count(l) > 1:
                continue
            if any((t < l and j != t) or (t == l and j < l) for j, t in zip(word, dest)):
                continue
            alpha = multidegree(l, dest)
            result[("profile", group, alpha, tuple(j for j, t in zip(word, dest) if t == l))] += 1
    assert len(result) == 1 and next(iter(result.values())) != 0
    return next(iter(result))


def injection(r, l, groups, I):
    choices = [tuple(combinations_with_replacement(words(r, i), n)) for i, n in groups]
    seen = set()
    large = sum(n for i, n in groups if i > I)
    for rows in product(*choices):
        image = []
        outside = 0
        keep = 0
        for t, group in enumerate(rows):
            for w in group:
                outside += sum(j >= l for j in w)
                code = specialized(w, l, t, I)
                keep += code[0] == "retained"
                image.append(code)
        assert keep <= large+outside//2
        key = tuple(sorted(image))
        assert key not in seen
        seen.add(key)
    return len(seen)


@cache
def product_schur(r, groups):
    """Compute the remaining product's character with a Weyl alternant."""
    weights = {(0,)*r: 1}
    for i, n in groups:
        nxt = Counter()
        factor = Counter()
        for multiset in combinations_with_replacement(words(r, i), n):
            factor[multidegree(r, sum(multiset, ()))] += 1
        for u, v in product(weights, factor):
            nxt[add(u, v)] += weights[u]*factor[v]
        weights = nxt
    out = Counter()
    for shape in weights:
        if tuple(sorted(shape, reverse=True)) == shape:
            z = sum(sign*weights.get(beta, 0) for beta, sign in weyl(shape))
            assert z >= 0
            if z:
                out[shape] = z
    return out


@cache
def multiply_row(shape, d):
    rows = [range(shape[i-1]-shape[i]+1) for i in range(1, len(shape))]
    return tuple(add(shape, (d-sum(t),)+t) for t in product(*rows) if sum(t) <= d)


@cache
def pieri(r, groups, rows):
    c = product_schur(r, groups)
    for size in rows:
        new = Counter()
        for shape, count in c.items():
            for target in multiply_row(shape, size):
                new[target] += count
        c = new
    return c


def profiles(i, n, l, I):
    types = []
    if i <= I:
        for j in (i-1, i):
            types.extend(multidegree(l, w) for w in words(l, j))
    for removed in range(n+1):
        for profile in combinations_with_replacement(types, removed):
            shared = (0,)*l
            for alpha in profile:
                shared = add(shared, alpha)
            private = tuple(c for t, c in Counter(profile).items() if sum(t) < i)
            yield (i, n-removed), shared, private


def check(r, l, groups, I, extra):
    tested = injection(r, l, groups, I)
    large = sum(n for i, n in groups if i > I)
    orig = pieri(r, groups, extra)
    total = sum(n for _, n in groups)
    outputs = [Counter() for _ in range(total+1)]
    count = 0
    for tup in product(*(profiles(i, n, l, I) for i, n in groups)):
        retained = tuple(sorted(m for m, _, _ in tup if m[1]))
        shared = (0,)*l
        rows = extra
        for _, a, b in tup:
            shared = add(shared, a)
            rows += b
        rows = tuple(sorted((d for d in shared+rows if d), reverse=True))
        outputs[sum(n for _, n in retained)].update(pieri(r, retained, rows))
        count += 1
    strict = mass = 0
    for nu, m in orig.items():
        cap = large+sum(nu[l:])//2
        q = sum(x[nu] for x in outputs[:cap+1])
        assert q >= m
        if cap < total:
            strict += 1
            mass += m
    assert strict
    print((r, l, groups, I, extra), tested, count, len(orig), strict, mass)
    return tested, count, len(orig), strict, mass


if __name__ == "__main__":
    cases = [
        (3, 1, ((2, 3),), 2, ()), (3, 2, ((2, 2), (2, 1)), 2, (1,)),
        (4, 2, ((2, 2), (2, 2)), 2, ()), (3, 1, ((3, 2), (2, 2)), 3, ()),
        (3, 2, ((3, 2), (2, 1)), 3, (2,)), (4, 2, ((3, 1), (2, 2)), 2, (1,)),
        (4, 3, ((3, 1), (2, 2)), 3, ()), (3, 2, ((4, 2),), 4, ()),
        (3, 1, ((2, 2), (2, 1), (3, 1)), 3, (1,)),
    ]
    print("(dim, l, groups (i,n), I, extra rows) monomials profiles shapes reduced shapes reduced mass")
    print("total", tuple(map(sum, zip(*(check(*c) for c in cases)))))
    assert product_schur(3, ((2, 2),))[(2, 2, 0)] == 1
    assert product_schur(3, ((4, 1),))[(2, 2, 0)] == 0
    print("Control: plain multiplication of two quadrics loses shape (2,2).")
    print("Section 12 capacity checks at a=10000. No assertion about onset.")
    a = 10000
    B, h, w = 2*floor(a*a/(2*log(a))), 3*a//4, 2*a//5*2
    for l in (1, 2, 5, 10, 20, 50):
        p = w*l+2*h
        X = B-a-1+h-l*(l-1)//2
        assert h+l <= 19*a//20 and w <= 19*a//20 and X >= 2
        assert 2*a < p <= (l+2)*a and a*(a+1)-B-p >= B >= w
        assert 0 <= B-w <= (a-h-l-2)//2*(2*((a+1)//2)) and (B-w) % 2 == 0
        print("l", l, "p", p, "p_l", 2*h, "residual", X)
