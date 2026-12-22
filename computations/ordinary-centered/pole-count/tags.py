"""Verify the new upper tags at the derivative, both recursions and final restoration."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linear-area"))
from collections import defaultdict
from functools import cache
from support import classes

assert __debug__
MOD = 1000000007
ONE = {(0, 0, 0, 0, 0, ()): 1}
U = {(1, 0, 0, 0, 0, ()): 1}
V = {(0, 1, 0, 0, 0, ()): 1}
X = {(0, 0, 1, 0, 0, ()): 1}
Z = {(0, 0, 0, 1, 0, ()): 1}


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
    for (a, b, c, j, tag, h), m in f.items():
        cap = order-a-b-c
        for (u, v, w, i, tag2, k), n in g.items():
            if u+v+w > cap:
                continue
            part = join(h, k)
            if part is not None:
                out[a+u, b+v, c+w, j+i, tag+tag2, part] += m*n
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
    return clean({(a, b, c, j, tag, t): m*pow(q, -h*j, MOD)
                  for (a, b, c, j, tag, t), m in f.items()})


def derivative(f):
    return clean({(a, b, c-1, j, tag, t): m*c for (a, b, c, j, tag, t), m in f.items() if c})


def project(f):
    out = defaultdict(int)
    for (a, b, c, j, tag, t), m in f.items():
        out[a, b, c, j, tag, sum(t)] += (-1)**(sum(t)-len(t))*m
    lifts = {}
    for (a, b, c, j, tag, n), m in clean(out).items():
        for t, den in classes(n):
            lifts[a, b, c, j, tag, t] = m*(-1)**(n-len(t))*inv(den)
    return clean(lifts)


def divdiff(f):
    out = defaultdict(int)
    for (a, b, c, j, tag, t), m in f.items():
        for i in range(j):
            out[a, b, c, i, tag, t] += m
    return clean(out)


def H(h, marked=False, k=1):
    return {(0, 0, 0, n*k if marked else 0, n*k, tuple(k*j for j in t)):
            pow(q, -h*n*k, MOD)*inv(den) % MOD
            for n in range(0, degree//k+1) for t, den in classes(n)}


def log_series(extra=False, plain=False):
    out = {}
    for k in range(1, degree+1):
        for i in range(2 if extra else 1, min(cut, degree//k)+1):
            for t, den in classes(i):
                key = tuple(k*j for j in t)
                if extra:
                    out[0, 0, 0, k, k, key] = inv(k*den)*pow(q, -k, MOD)
                else:
                    v = inv(k*den*(1-pow(q, k, MOD)))
                    out[0, 0, 0, k, k, key] = v
                    if k <= order:
                        out[0, 0, k, k, k if plain else k*i, key] = -v*pow(q, (1-i)*k, MOD)
    return clean(out)


def check():
    # U,V,x have total degree at most order. W = UV.
    gamma = sub(ONE, mul(sub(ONE, mul(U, Z)), sub(ONE, mul(V, Z)),
                          power_series(mul(U, V, Z)), power_series(mul(X, Z))))
    g = {h: {(a, b, c, 0, tag, t): m for (a, b, c, j, tag, t), m in gamma.items() if j == h}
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
        for (a, b, c, j, tag, t), m in f.items():
            assert j <= tag <= sum(t)
            for (u, v, w, _, _, _), n in L[j].items():
                if a+b+c+u+v+w <= order:
                    out[a+u, b+v, c+w, j if keep else 0, tag, t] += m*n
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
    C = D = N = true_C = {}

    for k in range(1, order+2):
        S = power_series(sub(shift(logP, k), logP), True)
        assert mul(P, S) == shift(P, k)
        R[k] = mul(S, power_series(sub(ONE, HY)))
        T[k] = mul(S, power_series(sub(ONE, H(k, True))))
        assert mul(P, T[k]) == shift(A, k)
        J = mul(H(1, k=k), EY)
        t = {(0, 0, k-1, 0, 0, ()): pow(q, k-1, MOD)*(1-q)*inv(1-pow(q, k, MOD))}
        zk = {(0, 0, 0, k, 0, ()): 1}
        pos = sub(H(1, k=k), ONE)
        actual = {(0, 0, 0, 0, sum(part), part): val
                  for (*_, part), val in pos.items() if sum(part) <= k*cut}
        true_C = add(true_C, mul(sub(sub(S, ONE), mul(zk, actual)), t))
        C = add(C, mul(sub(sub(S, ONE), mul(zk, pos)), t))
        D = add(D, mul(sub(R[k], J), t))
        N = add(N, mul(sub(mul(divdiff(HY), J), mul(divdiff(zk), pos)), t))
    differentiated = scale(derivative(apply(P, True)), (1-q)*inv(q))
    assert differentiated == low(apply(mul(P, true_C), True))
    def slice_tags(f):
        out = defaultdict(int)
        for (a,b,c,j,tag,part), val in f.items():
            if tag <= cut:
                out[a,b,c,j,part] += val
        return clean(out)
    correction = slice_tags(mul(EX, EY, apply(mul(P, sub(C, true_C)))))
    assert not correction
    assert all(j <= tag <= sum(part) for (a,b,c,j,tag,part) in C)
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
    plain = mul(power_series(log_series(plain=True),True),power_series(sub(ONE,H(0,True))))
    # Restore A only. Its discarded terms survive exactly when the
    # negative factors had consumed more tags than the final allowance.
    negative = {k:v for k,v in log_series().items() if k[2]}
    positive = {k:v for k,v in log_series().items() if not k[2]}
    H0inv = power_series(sub(ONE,H(0, True)))
    base = mul(power_series(positive,True),H0inv,F)
    lifted = power_series(negative,True)
    charged=mul(base,lifted)
    assert charged==mul(A,F)
    recovered=defaultdict(int)
    for (a,b,c,j,w,x),v in base.items():
        for (a1,b1,c1,j1,w1,x1),v1 in lifted.items():
            if not w+j1<=cut<w+w1 or a+b+c+c1>order or sum(x)+sum(x1)>degree:
                continue
            assert j+j1<=cut
            recovered[a,b,c+c1,j+j1,w+j1,join(x,x1)] += v*v1
    diff=slice_tags(apply(mul(sub(plain,A),F)))
    assert diff and diff == slice_tags(apply(clean(recovered)))
    print("q", q, "transverse", degree, "cap order", order,
          "derivative monomials", len(differentiated), "recursion depths", *counts,
          "cut", cut, "early discrepancy",len(correction),"restored entries",len(diff), "residual", len(F))


if __name__ == "__main__":
    for q, degree, order, cut in [(2, 5, 3, 3), (31, 6, 4, 4), (123457, 7, 4, 5)]:
        join.cache_clear()
        check()
