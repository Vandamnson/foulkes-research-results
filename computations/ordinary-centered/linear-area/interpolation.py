"""Exact polynomial checks with independent U,V,x and power sums over a prime field."""
from collections import defaultdict
from functools import cache
from support import classes

assert __debug__
MOD = 1000000007
ONE = {(0, 0, 0, 0, ()): 1}
U = {(1, 0, 0, 0, ()): 1}
V = {(0, 1, 0, 0, ()): 1}
X = {(0, 0, 1, 0, ()): 1}
Z = {(0, 0, 0, 1, ()): 1}


def clean(f):
    return {key: x % MOD for key, x in f.items() if x % MOD}


def scale(f, c):
    return clean({k: v*c for k, v in f.items()})


def add(*args):
    out = defaultdict(int)
    for f in args:
        for key, v in f.items():
            out[key] += v
    return clean(out)


def sub(f, g):
    return add(f, scale(g, -1))


@cache
def join(a, b):
    if sum(a)+sum(b) > degree:
        return None
    return tuple(sorted(a+b, reverse=True))


def mul2(f, g):
    out = defaultdict(int)
    for (a, b, c, j, h), m in f.items():
        cap = order-a-b-c
        for (u, v, w, i, k), n in g.items():
            if u+v+w > cap:
                continue
            part = join(h, k)
            if part is not None:
                out[a+u, b+v, c+w, j+i, part] += m*n
    return clean(out)


def mul(f, *args):
    for g in args:
        f = mul2(f, g)
    return f


def inv(x):
    return pow(x, -1, MOD)


def power_series(f, exponential=False):
    """exp(f) or 1/(1-f) for f of positive transverse or parameter degree."""
    val = term = ONE
    i = 0
    while term:
        i += 1
        term = mul(term, f)
        if exponential:
            term = scale(term, inv(i))
        val = add(val, term)
    return val


def shift(f, h):
    return clean({(a, b, c, j, t): m*pow(q, -h*j, MOD)
                  for (a, b, c, j, t), m in f.items()})


def derivative(f):
    return clean({(a, b, c-1, j, t): m*c for (a, b, c, j, t), m in f.items() if c})


def project(f):
    out = defaultdict(int)
    for (a, b, c, j, t), m in f.items():
        out[a, b, c, j, sum(t)] += (-1)**(sum(t)-len(t))*m
    lifts = {}
    for (a, b, c, j, n), m in clean(out).items():
        for t, den in classes(n):
            lifts[a, b, c, j, t] = m*(-1)**(n-len(t))*inv(den)
    return clean(lifts)


def divdiff(f):
    out = defaultdict(int)
    for (a, b, c, j, t), m in f.items():
        for i in range(j):
            out[a, b, c, i, t] += m
    return clean(out)


def H(h, marked=False, k=1):
    return {(0, 0, 0, n*k if marked else 0, tuple(k*j for j in t)):
            pow(q, -h*n*k, MOD)*inv(den) % MOD
            for n in range(0, degree//k+1) for t, den in classes(n)}


def log_series(extra=False):
    out = {}
    for k in range(1, degree+1):
        for i in range(2 if extra else 1, degree//k+1):
            for t, den in classes(i):
                key = tuple(k*j for j in t)
                if extra:
                    out[0, 0, 0, k, key] = inv(k*den)*pow(q, -k, MOD)
                else:
                    v = inv(k*den*(1-pow(q, k, MOD)))
                    out[0, 0, 0, k, key] = v
                    if k <= order:
                        out[0, 0, k, k, key] = -v*pow(q, (1-i)*k, MOD)
    return clean(out)


def check():
    # U,V,x have total degree at most order. W = UV.
    gamma = sub(ONE, mul(sub(ONE, mul(U, Z)), sub(ONE, mul(V, Z)),
                          power_series(mul(U, V, Z)), power_series(mul(X, Z))))
    g = {h: {(a, b, c, 0, t): m for (a, b, c, j, t), m in gamma.items() if j == h}
         for h in range(1, order+1)}
    L = [ONE]
    for j in range(degree):
        y = pow(q, -j, MOD)
        ratio = mul(sub(ONE, scale(U, y)), sub(ONE, scale(V, y)),
                    power_series(scale(mul(U, V), y)), power_series(scale(X, y)))
        assert ratio == sub(ONE, add(*(scale(g[h], pow(y, h, MOD)) for h in g)))
        L.append(mul(L[-1], ratio))

    def apply(f, keep=False):
        out = defaultdict(int)
        for (a, b, c, j, t), m in f.items():
            assert j <= sum(t)
            for (u, v, w, _, _), n in L[j].items():
                if a+b+c+u+v+w <= order:
                    out[a+u, b+v, c+w, j if keep else 0, t] += m*n
        return clean(out)

    def low(f):
        return {key: n for key, n in f.items() if sum(key[:3]) < order}

    EX, EY = [power_series(sub(ONE, H(i))) for i in (0, 1)]
    HY = H(1, True)
    logP = log_series()
    P = power_series(logP, True)
    A = mul(P, power_series(sub(ONE, H(0, True))))
    E = power_series(log_series(True), True)
    R, T = {}, {}
    C = D = N = {}
    for k in range(1, order+2):
        S = power_series(sub(shift(logP, k), logP), True)
        assert mul(P, S) == shift(P, k)
        R[k] = mul(S, power_series(sub(ONE, HY)))
        T[k] = mul(S, power_series(sub(ONE, H(k, True))))
        assert mul(P, T[k]) == shift(A, k)
        J = mul(H(1, k=k), EY)
        t = {(0, 0, k-1, 0, ()): pow(q, k-1, MOD)*(1-q)*inv(1-pow(q, k, MOD))}
        zk = {(0, 0, 0, k, ()): 1}
        pos = sub(H(1, k=k), ONE)
        C = add(C, mul(sub(sub(S, ONE), mul(zk, pos)), t))
        D = add(D, mul(sub(R[k], J), t))
        N = add(N, mul(sub(mul(divdiff(HY), J), mul(divdiff(zk), pos)), t))
    differentiated = scale(derivative(apply(P, True)), (1-q)*inv(q))
    assert differentiated == low(apply(mul(P, C), True))
    assert project(C) == {}
    col = project(D)
    assert mul(sub(Z, ONE), divdiff(col)) == col
    D0 = sub(D, col)
    N0 = add(N, mul(HY, divdiff(col)))
    assert C == add(mul(HY, D0), mul(sub(Z, ONE), N0))
    assert not project(D0) and not project(N0)
    assert {i: x for i, x in D0.items() if not i[2]} == sub(E, ONE)

    def push(f, layers):
        return add(*(mul(g[h], layers[h], shift(f, h)) for h in g))

    # Iterate both recursions on the entire polynomial. Compare at every stage.
    F = sub(D0, push(N0, R))
    lhs = mul(EY, apply(mul(P, C)))
    assert lhs == mul(EY, apply(mul(P, HY, F)))
    counts = []
    for i, layers in ((1, R), (0, T)):
        total = {}
        n = 0
        while F:
            n += 1
            total = add(total, F)
            F = scale(push(mul(divdiff(H(i, True)), F), layers), -1)
        counts.append(n)
        F = total
        if i:
            assert lhs == apply(mul(P, F))
    assert apply(mul(A, F)) == mul(EX, lhs)
    assert not project(F)
    assert {i: x for i, x in F.items() if not sum(i[:3])} == sub(E, ONE)
    assert total
    print("q", q, "transverse", degree, "cap order", order,
          "derivative monomials", len(differentiated), "recursion depths", *counts,
          "final residual terms", len(F))


if __name__ == "__main__":
    for q, degree, order in [(2, 5, 4), (31, 6, 5), (123457, 8, 5)]:
        join.cache_clear()
        check()
