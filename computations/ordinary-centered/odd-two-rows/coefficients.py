"""Evaluate labelled distinguished-site terms in F_p[e,f]/(e^2,f^2)."""
from functools import cache
from random import Random

P = 1009
assert __debug__ and all(P % i for i in range(2, 32))
rng = Random(4598246)
zero = (0, 0, 0, 0)
one = (1, 0, 0, 0)


def plus(g, h):
    return tuple((a+b) % P for a, b in zip(g, h))


def times(g, h):
    a, b, c, d = g
    u, v, w, t = h
    return a*u % P, (a*v+b*u) % P, (a*w+c*u) % P, (a*t+b*w+c*v+d*u) % P


def scale(g, k):
    return tuple(a*k % P for a in g)


def power(g, n):
    assert n >= 0
    u = one
    for _ in range(n):
        u = times(u, g)
    return u


def columns(degrees, rho):
    d = list(degrees)
    cols = []
    for i in range(rho[0]):
        count = sum(v > i for v in rho)
        col = tuple(sorted(range(len(d)), key=lambda j: -d[j])[:count])
        for j in col:
            d[j] -= 1
        cols.append(col)
    assert all(v == 0 for v in d)
    return cols


def test(tail, L, r, beta, direct):
    a = len(tail)+1
    q, B = tail[0], a-L
    s, ell = q-a, q-B
    S = sum(max(0, t-a-1) for t in tail)
    C = sum(t > a+1 for t in tail)
    T = sum(t <= a for t in tail)
    U = sum(max(0, t-a) for t in tail)+s-a
    assert a % 2 and T > S and T > 2*U+3+C and U > 0
    rho = [q-t for t in reversed(tail) if t < q]
    alpha = [u-v for u, v in zip(r, beta)]
    assert len(r) == len(beta) == a and min(alpha) >= 0
    assert sum(r) == B and sum(rho) == a*s-B and rho[0] < ell
    if direct:
        assert sum(beta) == 2 and max(beta) == 1 and L <= T-S+1
    else:
        assert min(sum(alpha)-max(alpha), sum(beta)-max(beta)) >= 3
        assert L > T-S+1 and max(r) <= s-L*(L-1)//2
    cols = columns([s-z for z in r], rho)

    def row(total):
        vals = [rng.randrange(1, P) for _ in range(a-1)]
        return vals+[(total-sum(vals)) % P]

    t, u, v = row(-1), row(0), row(0)
    X = [one, zero]+[(i, j, 0, 0) for i, j in zip(t, u)]
    Z = [zero, one]+[(i, 0, j, 0) for i, j in zip(t, v)]
    Y = [[0, 0]+row(0) for _ in rho]

    @cache
    def bracket(i, j):
        return plus(times(X[i], Z[j]), scale(times(X[j], Z[i]), -1))

    @cache
    def lower(C):
        if 0 in C or 1 in C:
            return 0
        m = [[row[k] for k in C] for row in Y[:len(C)]]
        det = 1
        for j in range(len(m)):
            pivot = next((i for i in range(j, len(m)) if m[i][j]), None)
            if pivot is None:
                return 0
            if pivot != j:
                m[pivot], m[j] = m[j], m[pivot]
                det = -det
            det = det*m[j][j] % P
            inv = pow(m[j][j], -1, P)
            for i in range(j+1, len(m)):
                c = m[i][j]*inv % P
                for k in range(j, len(m)):
                    m[i][k] = (m[i][k]-c*m[j][k]) % P
        return det

    @cache
    def minor(C):
        acc = zero
        for i in range(len(C)):
            for j in range(i+1, len(C)):
                rem = C[:i]+C[i+1:j]+C[j+1:]
                acc = plus(acc, scale(bracket(C[i], C[j]), (-1)**(i+j+1)*lower(rem)))
        return acc

    tallies = [0]*3
    for i in range(a+2):
        for j in range(a+2):
            if i == j:
                continue
            old = [k for k in range(a+2) if k not in (i, j)]
            out = power(bracket(i, j), ell-rho[0])
            for k, A, B0 in zip(old, alpha, beta):
                out = times(out, power(bracket(k, j), A))
                out = times(out, power(bracket(i, k), B0))
            for col in cols:
                if out != zero:
                    out = times(out, minor((i, j)+tuple(old[c] for c in col)))
            n = int(i > 1)+int(j > 1)
            if not n:
                if i == 1:
                    out = scale(out, (-1)**q)
                expected = one
                for col in cols:
                    expected = scale(expected, lower(tuple(c+2 for c in col)))
                for k, A, B0 in zip(old, alpha, beta):
                    expected = times(expected, power(X[k], B0 if i else A))
                    expected = times(expected, power(Z[k], A if i else B0))
                assert out == expected and out[0]
                assert direct or out[-1]
            elif direct:
                if n == 2 or i > 1:
                    assert not out[0]
            else:
                assert out == zero
            tallies[n] += 1
    assert tallies == [2, 4*a, a*(a-1)]
    print(a, s, L, "direct" if direct else "mixed", *tallies)


print("a s L test terms-with-0-1-2-old-distinguished-sites")
test([14]+[9]*5+[7, 7], 3, [4, 1, 1]+[0]*6, [0, 1, 1]+[0]*6, True)
test([14]+[9]*5+[7, 7], 3, [2]*3+[0]*6, [1, 1]+[0]*7, True)
test([21]*3+[20]+[17]*9+[16, 15, 15], 3, [1]*14+[0]*3, [1]*7+[0]*10, False)
test([23]*4+[20]+[19]*10+[18, 17, 17], 3, [1]*16+[0]*3, [1]*8+[0]*11, False)
