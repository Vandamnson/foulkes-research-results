"""Exterior identities over Z. A mask indexes an increasing wedge of basis forms."""
from itertools import combinations
from math import factorial
from random import Random


def sign(x, y):
    count = 0
    while x:
        bit = x & -x
        count += (y & (bit - 1)).bit_count()
        x ^= bit
    return (-1) ** count


def wedge(*terms):
    out = {0: 1}
    for term in terms:
        nxt = {}
        for x, a in out.items():
            for y, b in term.items():
                if not x & y:
                    key = x | y
                    nxt[key] = nxt.get(key, 0) + a * b * sign(x, y)
        out = {x: a for x, a in nxt.items() if a}
    return out


def add(*terms):
    out = {}
    for term in terms:
        for x, a in term.items():
            out[x] = out.get(x, 0) + a
    return {x: a for x, a in out.items() if a}


def mul(c, term):
    return {x: c * a for x, a in term.items() if c * a}


def e(i):
    return {1 << i: 1}


def ext(mask, dim):
    return [i for i in range(dim) if (1 << i) & mask]


def parts(form, degree, dim):
    out = [{} for _ in range(degree+1)]
    for mask, a in form.items():
        ids = ext(mask, dim)
        assert len(ids) == degree
        parts = wedge(*(add(e(i), e(dim+i)) for i in ids))
        for k, v in parts.items():
            z = (k & ((1 << dim) - 1)).bit_count()
            out[z][k] = a*v
    return out


def formulas(X, chi, j, dim):
    R, Q, P = parts(X, 2, dim)
    c0, c1, c2, c3 = parts(chi, 3, dim)
    q = [wedge()]
    for _ in range(j):
        q.append(wedge(q[-1], Q))
    M = wedge(add(wedge(c1, Q), mul(-1, wedge(c2, R)), wedge(c0, P)), q[j-2])
    S = mul(-(j-1)*(j-2), wedge(add(wedge(c1, P, R), mul(-1, wedge(c0, P, Q)),
                                      mul(-1, wedge(c3, R, R))), q[j-3]))
    return q[j], M, S


def compatibility():
    rng = Random(8301)
    n = 0
    for dim in (5, 6, 7, 8):
        X = {(1 << i) | (1 << j): rng.randrange(-3, 4)
             for i, j in combinations(range(dim), 2)}
        for i in range(dim):
            for j in range(3, dim):
                A, M, S = formulas(X, wedge(e(i), X), j, dim)
                assert M == wedge(e(i+dim), A)
                # Input markers precede the output in the combined exterior product.
                mask = (1 << dim)-1
                marked = mul((-1)**j, A)
                for key, value in marked.items():
                    im, om = key & mask, key >> dim
                    if not (om & (1 << i)):
                        wanted = value*sign(1 << i, om)
                        assert M[im | ((om | (1 << i)) << dim)] == wanted
                assert S == {}
                n += 1
    print("full exterior compatibility identities", n)


def pair_power(s, m, first):
    # Divided power of the sum of the selected bivectors.
    return {sum(3 << (2*i+1) for i in choice): 1
            for choice in combinations(range(first, s), m)}


def dual_zeta(s, m):
    full = (1 << (2*s+1))-1
    return {x ^ full: sign(x ^ full, x)
            for x in pair_power(s, s-m, 0)}


def output_transform(x, dim):
    # Pull back by K at delta=1. A weak pair is also weighted by delta^{-2}.
    indices = ext(x, dim)
    assert 0 not in indices
    a = wedge(*(mul(-1, e(i+1)) if i % 2 else e(i-1) for i in indices))
    return next(iter(a.items()))


def pole_table(form, chiweak, dim):
    old = (1 << dim)-1
    data = {}
    for k, a in form.items():
        u, v = k & old, k >> dim
        if v & 7 != 6:
            continue
        # Each weak X contributes two weak indices and one delta.
        weak = (u & 6).bit_count() + 2 - chiweak
        assert weak % 2 == 0 and weak >= 0
        power = weak//2-2
        y, b = output_transform(v, dim)
        data.setdefault(u, []).append((y, a*b, power))
    return data


def poles():
    counts = [0]*4
    for s, js in ((3, range(3, 5)), (4, range(3, 7)), (5, (4, 5, 7)), (6, (5, 7))):
        dim = 2*s+1
        X = pair_power(s, 1, 0)
        for j in js:
            n = j-1
            denom = (-1)**(n*(n-1)//2)*factorial(n)
            for i, k in ((1, 2), (1, 3), (2, 6), (3, 4), (3, 5)):
                chi = wedge(e(0), e(i), e(k))
                cw = int(i <= 2) + int(k <= 2)
                _, M, S = formulas(X, chi, j, dim)
                tabM, tabS = (pole_table(A, cw, dim) for A in (M, S))
                for m in range((j-1)//2 + 1):
                    d = n-2*m
                    zeta = dual_zeta(s, m)
                    expected = wedge({6: 1}, pair_power(s, m, 1))
                    for ids in combinations(range(1, dim), d):
                        F = {sum(1 << a for a in ids): 1}
                        # Track whether the complement of the zeta term contains the weak pair.
                        ans = {}
                        for z, coefficient in zeta.items():
                            for u, c in wedge({z: coefficient}, F).items():
                                for table in ((tabM,) if d else (tabM, tabS)):
                                    for y, a, power in table.get(u, []):
                                        t = power + int(not (z & 6))
                                        assert t >= -1
                                        if t == -1:
                                            ans[y] = ans.get(y, 0) + a*c
                        ans = {y: a for y, a in ans.items() if a}
                        mult = denom*d//n if d else denom*m*(s-m-1)
                        assert ans == mul(mult*int(cw == 2), wedge(expected, F)), (s, j, i, k, m, ids, ans)
                        counts[0] += 1
                        counts[1] += int(bool(ans))
                        counts[2] += int(not d and bool(ans))
                        counts[3] += int(cw != 2)
    print("pole coefficient tests, nonzero, scalar exceptions detected, off-pair tests", *counts)


if __name__ == "__main__":
    compatibility()
    poles()
