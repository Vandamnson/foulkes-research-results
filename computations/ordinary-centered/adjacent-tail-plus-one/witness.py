"""Section 9 in small ranks. All coefficients are integral."""
from collections import Counter
from itertools import combinations, permutations
from math import comb

assert __debug__


def sign(n):
    return (-1)**n


def sg(p):
    return sign(sum(x > y for i, x in enumerate(p) for y in p[i+1:]))


def mask(block):
    return sum(1 << i for i in block)


def canonical(sites):
    odd = [m for m in sites if m.bit_count() % 2]
    if len(set(odd)) != len(odd):
        return (), 0
    return tuple(sorted(sites)), sg(odd)


def top_coeff(a, n):
    # All assignments giving three prescribed nonempty cuts on copies of X_c.
    h = 2*a-2
    top = (1 << h)-1
    blocks = (range(a-2), range(a-2, h-2), range(h-2, h))
    target = tuple(sorted([top ^ mask(c) for c in blocks]+[top]*(n-3)))
    assert min(m.bit_count() for m in target) >= a
    value = 0
    for alloc in permutations(range(n), 3):
        cur = [top]*n
        v = 1
        for slot, block in zip(alloc, blocks):
            for i in block:
                v *= sign(sum(x.bit_count() for x in cur[:slot]))
                v *= sign((cur[slot] & ((1 << i)-1)).bit_count())
                cur[slot] ^= 1 << i
        key, s = canonical(cur)
        assert key == target
        value += v*s
    return target, value


def test(a):
    q, w, u, c = 2*a, a-3, 2*a-1, 2*a-2
    full = (1 << q)-1
    J = (1 << (a-1))-1
    assert a*a-4*a+6+q+a+1+2*(a-4)+1 == a*(a+1)
    assert a*a-6*a+6 >= 2*a-2
    v = Counter()
    for I in combinations(range(u), a-1):
        x = (1 << u) | mask(I)
        y = full ^ x
        v[(x, y)] = sg((u,)+I+tuple(j for j in range(u) if y >> j & 1))
    assert len(v) == comb(u, a-1)
    for i in range(u):
        # Replacing the designated volume letter by i gives zero.
        out = Counter()
        for (x, y), coeff in v.items():
            if x >> i & 1:
                continue
            new = (x ^ (1 << u)) | (1 << i)
            key, h = canonical((new, y))
            out[key] += coeff*h*sign((x & ((1 << i)-1)).bit_count())
        assert not any(out.values())

    L, val = top_coeff(a, w)
    bigger, topval = top_coeff(a, w+1)
    X = (1 << c)-1
    assert val and bigger == L+(X,)
    assert topval*bigger.count(X) == val*(w+1)
    # Extract a summand with two different c-sites and no c in L.
    I = tuple(range(1,a))
    x = (1 << u) | mask(I)
    y = full ^ x
    z = (1 << c) | J
    key, h = canonical((z, x, y)+L)
    assert y != z and x >> c & 1 == 0 and y >> c & 1 == 1
    assert all(t >> c == 0 for t in L)
    result = val*v[x, y]*h*sign(a-1)**2
    assert result and len(key) == a
    print(a, len(v), u, val, result, topval)


print("a terms-of-K replacement-tests L-coefficient P_c-coefficient undivided-output")
for a in range(7, 11):
    test(a)
