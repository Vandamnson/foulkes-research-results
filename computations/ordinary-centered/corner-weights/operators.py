"""Two independent realizations of extraction, and the multiplication adjoint.

Only the standard library is needed. Basis, raising operators, raw extraction
and the cross-transposition operator are shared with the Pieri example.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pieri-cuts"))
from example import apply, basis, content, highest, lift, omega


def labels(lam):
    a = len(lam)
    ranges = [range(min(a, x-y)+1) for x, y in zip(lam, lam[1:])]
    for t in product(*ranges):
        if sum(t) <= a:
            yield tuple(x-h for x, h in zip(lam, t+(a-sum(t),)))


def shifts(lam):
    return tuple(y+len(lam)-i-1 for i, y in enumerate(lam))


def strip_weights(lam, nu):
    x = shifts(lam)
    y = shifts(nu)
    return tuple(-Q(prod(t-s for t in y), prod(t-s for t in x if t != s)) for s in x)


def corners(lam):
    x = shifts(lam)
    return tuple(Q(prod(1+t-s for t in x), prod(t-s for t in x if t != s)) for s in x)


def factor(lam, nu):
    return prod(prod(range(y+1, x+1)) for x, y in zip(shifts(lam), shifts(nu)))


def adjacent(word):
    # Each paired site has its old letter powers and an auxiliary dual exponent.
    # This acts on averages over simultaneous permutations of the paired sites.
    out = defaultdict(int)
    for j, (r, e) in enumerate(word):
        if e:
            for i, (p, d) in enumerate(word):
                if i == j:
                    out[word] -= e*sum(r)
                    continue
                for k, value in enumerate(r):
                    if value:
                        w = list(word)
                        left, right = list(p), list(r)
                        left[k] += 1
                        right[k] -= 1
                        w[i] = (tuple(left), d+1)
                        w[j] = (tuple(right), e-1)
                        out[tuple(sorted(w))] -= e*value
    return out


def append_dual(word):
    return {tuple((v, 1) for v in word): 1}


def split(word):
    counts = Counter(word)
    return {word[:i]+word[i+1:]+(v,): Q(counts[v], len(word)) for i, v in enumerate(word)}


def stabilizer(word):
    return prod(factorial(k) for k in Counter(word).values())


def norm(word, mode):
    if mode == 'paired':
        front = word
        f = prod(factorial(e)*prod(map(factorial, v)) for v, e in front)
    else:
        front = word[:-1] if mode == 'last' else word
        f = prod(prod(map(factorial, v)) for v in word)
    return Q(f*stabilizer(front), factorial(len(front)))


def forms(cols, mode):
    return [{w: x*norm(w, mode) for w, x in vec.items()} for vec in cols]


def gram(left, right):
    return tuple(sum((x*v.get(k, 0) for k, x in u.items()), Q(0)) for u in left for v in right)


def project(cols, mode, op, eigen):
    """Recover all compressed spectral projections from a finite sequence of moments."""
    assert len(set(eigen.values())) == len(eigen)
    n = len(eigen)
    left = forms(cols, mode)
    moments = [gram(left, cols)]
    for j in range(1, n):
        cols = [apply(op, col) for col in cols]
        moments.append(gram(left, cols))
    result = {}
    for nu, v in eigen.items():
        poly = [Q(1)]
        for u in eigen.values():
            if u != v:
                poly = [(x-u*y)/(v-u) for x, y in zip([0]+poly, poly+[0])]
        result[nu] = tuple(sum(c*x for c,x in zip(poly, row)) for row in zip(*moments))
    return result


def compare(blocks, base, weights, value):
    for i, x in enumerate(base):
        assert sum(weights[nu]*m[i] for nu, m in blocks.items()) == value*x


def test(a, b, lam):
    assert sum(lam) == a*b and len(lam) == a and not any(lam[3:])
    wt = lam[:3]
    X, Y = highest(basis(a, b, wt)), highest(basis(b, a, wt))
    GX, GY = gram(forms(X, 'source'), X), gram(forms(Y, 'source'), Y)
    assert X and Y
    signed = list(labels(lam))
    honest = [nu for nu in signed if nu[-1] >= 0]
    cdual = content((0,)*(a-1)+(-a,))
    H = {nu: content(nu)-content(lam)-cdual for nu in signed}
    L = {nu: content(lam)-content(nu)-content((a,)) for nu in honest}
    R = project([apply(append_dual, x) for x in X], 'paired', adjacent, H)
    raw = project([apply(lift, x) for x in X], 'last', omega, L)
    T = project([apply(split, y) for y in Y], 'last', omega, L)
    for nu in honest:
        assert raw[nu] == tuple(factor(lam, nu)*z for z in R[nu])
    compare(R, GX, dict.fromkeys(R, 1), 1)
    compare(T, GY, dict.fromkeys(T, 1), 1)
    q = corners(lam)
    beta = tuple(s*c/b for s, c in zip(shifts(lam), q))
    assert sum(q) == sum(beta) == a
    w = {nu: strip_weights(lam, nu) for nu in signed}
    for nu in signed:
        assert sum(w[nu]) == a and min(w[nu]) >= 0
        assert all((u > 0) == (n < x) for x,n,u in zip(lam, nu, w[nu]))
    for nu in signed:
        assert -H[nu] == sum(u*x for u,x in zip(w[nu], shifts(lam)))
    for i in range(a):
        row = {nu: u[i] for nu, u in w.items()}
        compare(R, GX, row, q[i])
        compare(T, GY, row, beta[i])
        mu = (a-2)*b+2*shifts(lam)[i]
        compare(R, GX, {nu: -H[nu]*z for nu,z in row.items()}, q[i]*mu)
        tilt = {nu: z*(-H[nu]-(a-2)*b)/(2*b) for nu,z in row.items()}
        compare(R, GX, tilt, beta[i])
    negative = sum(any(R[nu]) for nu in signed if nu[-1] < 0)
    print('a b shape', a, b, lam, 'dimensions', len(X), len(Y))
    print('nonzero source blocks', sum(any(v) for v in raw.values()), 'plus signed', negative,
          'target', sum(any(v) for v in T.values()))
    print('source', *q, 'target', *beta)
    return R, raw, T, GX, GY


if __name__ == '__main__':
    for args in [(3, 5, (9, 4, 2)), (3, 7, (12, 6, 3)), (4, 5, (16, 4, 0, 0)),
                 (4, 6, (16, 4, 4, 0))]:
        test(*args)
    print('verified all Gram entries, raw extraction scales and the mixed moment')
