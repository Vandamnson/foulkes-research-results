"""Exact weighted column sums for both operators and a left inverse.
Test the complete multilinear vector space at each listed degree, with one
auxiliary coordinate when p is positive.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'growing-order'))
from formal import choices, expand, first, partitions, recover

assert __debug__


def inputs(P, p):
    for blocks in partitions(P):
        for sizes in product(*(range(k+1 if k >= 2 else 1) for x, _, k in blocks)):
            if sum(sizes) == p:
                yield tuple((x, (0,)*u, k-u) for (x, _, k), u in zip(blocks, sizes))


def cost(word, t, L, r):
    if t:
        return L**len(word)
    z = sum(map(first, word))
    return L**(len(word)-z)*(L if z else r)


def observed(power, word, t, L):
    if any(not x for x, b, w in word):
        return 0
    omega = [len(x)-b-w for x, b, w in word]
    nonzero = sorted(u for u in omega if u)
    B = len(word)
    if t:
        return L**B if not nonzero and power == t-1 else 0
    z = sum(map(first, word))
    pure = any(len(x) == 2 and not (b or w) for x, b, w in word)
    if power == 1 and nonzero == [2] and pure:
        return Q(L**(B-z), comb(z+2, 2))
    if power or z:
        return 0
    if nonzero == [-1, 2] and pure:
        h = len(word[omega.index(-1)][0])
        return Q(L**B, (B-1)*h)
    if nonzero == [1] and len(word[omega.index(1)][0]) >= 2:
        return L**B
    return 0


def add_scaled(output, scalar, column):
    for key, value in column.items():
        output[key] += scalar*value


def check(r, p, t):
    n = max(3, r+p)
    P, L = r+p-t, 2*n
    a = 8192*n*n+1
    A, err, obs = {}, {}, {}
    for col in inputs(P, p):
        tag = tuple(sorted((x, len(b), h) for x, b, h in col))
        assert tag not in A
        table = defaultdict(int)
        for *key, mult in choices(col, t):
            table[tuple(key)] += mult
        full, leading = expand(table, r, a)
        for key in set(full) | set(leading):
            c = observed(*key, t, L)
            if c and (full[key] or leading[key]):
                obs[key] = c
        A[tag] = {key: c for key, c in leading.items() if c and key in obs}
        err[tag] = {key: full[key]-leading[key] for key in full
                    if key in obs and full[key] != leading[key]}
    if not A:
        return

    def invert(f):
        if t:
            return {word: Q(val, 2*t) for (power, word), val in f.items() if val}
        high, linear, _ = recover(f, L)
        residual = defaultdict(Q, f)
        for key, val in {**high, **linear}.items():
            add_scaled(residual, -val, A[key])
        low = recover(residual, L)[2]
        return {**high, **linear, **low}

    # Check the left inverse on a basis, then take weighted l1 operator
    # norms on the whole domain by using all column sums.
    norm_R = norm_err = norm_Rerr = Q(0)
    wt = {key: cost(key, t, L, r) for key in A}
    def vnorm(g):
        return sum(abs(x)*wt[k] for k, x in g.items())
    for key in obs:
        got = invert({key: Q(1)})
        norm_R = max(norm_R, Q(vnorm(got), obs[key]))
    for key in A:
        assert invert(A[key]) == {key: 1}, (r, p, t, key)
        num = sum(abs(v)*obs[j] for j, v in err[key].items())
        norm_err = max(norm_err, Q(num, wt[key]))
        norm_Rerr = max(norm_Rerr, Q(vnorm(invert(err[key])), wt[key]))
    x = Q(n*n, a-n)
    assert norm_R <= 30 and norm_err <= 244*x
    assert norm_Rerr <= norm_R*norm_err < 1
    print('r', r, 'p', p, 't', t, 'matrix', len(obs), 'by', len(A),
          'recovery', norm_R, 'error <=', (norm_err*10**8).__ceil__(), 'x 10^-8')


if __name__ == '__main__':
    for r, p in [(1, 2), (1, 3), (3, 0), (3, 1), (3, 2), (5, 0)]:
        for t in range(r+1):
            check(r, p, t)
