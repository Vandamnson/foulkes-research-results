"""Certify rank by comparing trace bounds on the two intermediate spaces."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

from operators import content, labels, factor, forms, gram, apply, basis, highest, omega
from example import letters, kernel, combine, primitive, mul


def intermediate(n, d, a, wt):
    for u in letters(a):
        old = tuple(x-y for x,y in zip(wt, u))
        if min(old) >= 0:
            for word in basis(n, d, old):
                yield word+(u,)


def blocks(n, d, a, lam):
    # Cross Casimir separates all the old labels in this example.
    weights = {nu: content(lam)-content(nu)-content((a,))
               for nu in labels(lam) if nu[-1] >= 0}
    assert len(set(weights.values())) == len(weights)
    cols = highest(intermediate(n, d, a, lam[:3]), True)
    op = [apply(omega, x) for x in cols]
    result = {}
    for nu, c in weights.items():
        coords = kernel([combine(((1, y), (-c, x))) for x, y in zip(cols, op)])
        result[nu] = [primitive(combine((t, cols[i]) for i,t in v.items())) for v in coords]
    assert sum(map(len, result.values())) == len(cols)
    return result


def insert(word):
    # Fischer adjoint of taking one letter from each donor.
    old, u = word[:-1], word[-1]
    out = defaultdict(int)
    for order in product(range(len(u)), repeat=len(old)):
        if any(order.count(i) != k for i,k in enumerate(u)):
            continue
        new = []
        coeff = 1
        left = list(u)
        for z, i in zip(old, order):
            powers = list(z)
            powers[i] += 1
            new.append(tuple(powers))
            coeff *= left[i]
            left[i] -= 1
        out[tuple(sorted(new))] += coeff
    return out


def solve(cols, rhs):
    # Exact elimination for full column rank. Also used for an inconsistent system.
    rows = [list(row) for row in zip(*cols, rhs)]
    n = len(cols)
    for i in range(n):
        pivot = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [Q(x, rows[i][i]) for x in rows[i]]
        for j, row in enumerate(rows):
            if j != i:
                rows[j] = [x-row[i]*v for x,v in zip(row, rows[i])]
    if any(r[-1] for r in rows[n:]):
        return None
    return [r[-1] for r in rows[:n]]


def squared_norm(cols, op):
    # Hilbert-Schmidt norm squared, correcting for a nonorthogonal domain basis.
    n = len(cols)
    if not n:
        return Q(0)
    images = [apply(op, x) for x in cols]
    G = gram(forms(cols, 'last'), cols)
    H = gram(forms(images, 'source'), images)
    Gcols = [G[i::n] for i in range(n)]
    return sum(solve(Gcols, H[i::n])[i] for i in range(n))


def costs(a,b,lam):
    assert len(lam)==a and not any(lam[3:]) and sum(lam)==a*b
    source = blocks(a,b-1,a,lam)
    target = blocks(b-1,a,a,lam)
    rows = []
    for nu, cols in source.items():
        A = content(lam)-content(nu)+a*(3*a-1)//2
        R = squared_norm(cols, insert)/factor(lam,nu)
        T = squared_norm(target[nu], mul)
        rows.append((nu,A,R,T))
    return rows


def verify():
    a,b,lam = 3,5,(9,4,2)
    r = lam[-1]
    assert r == a-1
    print('a b lambda',a,b,lam)
    print('nu A tr(R) weighted-source target')
    demand = supply = Q(0)
    for nu,A,R,T in costs(a,b,lam):
        w = Q(A-a*r, a*(b-r))
        assert 0 <= w*R <= T
        demand += w*R
        supply += T
        print(nu, A, R, w*R, T)
    print('total', demand, supply)
    assert (demand,supply) == (1,2)


def diagonal_sums(matrices, weights):
    # Entry (i,j) of the arrays is a Gram form, in any common source
    # or target basis. The inverse of the sum normalizes all forms at once.
    M = tuple(sum(weights[k]*m[i] for k,m in matrices.items())
              for i in range(len(next(iter(matrices.values())))))
    n = next(j for j in range(len(M)+1) if j*j == len(M))
    cols = [M[i::n] for i in range(n)]
    return {k: weights[k]*sum(solve(cols, m[i::n])[i] for i in range(n))
            for k,m in matrices.items()}


def scores(R, T, scale):
    s = diagonal_sums(R, {nu: Q(1,z) for nu,z in scale.items()})
    t = diagonal_sums(T, scale)
    return s, t, sum(max(s[nu]-t[nu],0) for nu in R)


def check_obstruction():
    from operators import test, strip_weights, corners, shifts
    a,b,lam = 4,5,(16,4,0,0)
    _,raw,T,GX,_ = test(a,b,lam)
    # Stack all row identities, including the off-diagonal Gram entries.
    M = [tuple(w*v for w in strip_weights(lam,nu) for v in m)
         for nu,m in raw.items() if any(m)]
    y = tuple(q*x*v/b for q,x in zip(corners(lam), shifts(lam)) for v in GX)
    assert len(M)==4 and solve(M,y) is None
    print('scalar rescaling: column rank 4, augmented rank 5')
    _,_,gap = scores(raw,T,dict.fromkeys(T,1))
    assert gap==Q(340781,586300)
    print('trace bound with metric change', gap)


def check_scaling(a,b,lam):
    from math import isqrt
    from operators import lift, split, project
    X = highest(basis(a,b,lam[:3]))
    Y = highest(basis(b,a,lam[:3]))
    L = {nu: content(lam)-content(nu)-content((a,)) for nu in labels(lam) if nu[-1]>=0}
    raw = project([apply(lift, x) for x in X], 'last', omega, L)
    T = project([apply(split, y) for y in Y], 'last', omega, L)
    print('a b lambda',a,b,lam,'dimensions',len(X),len(Y))
    # Rounding gives an exact rational calculation, no floating point tolerances.
    scales = [dict.fromkeys(L,1),{nu:isqrt(factor(lam,nu)) for nu in L}]
    bounds = []
    for scale in scales:
        s,t,d = scores(raw,T,scale)
        assert sum(s.values())==len(X) and sum(t.values())==len(Y)
        bounds.append(d)
    print('unit scales',bounds[0])
    print('integer square root scales', *scales[1].values())
    print('scaled bound lies in', int(10000*bounds[1]),'to',int(10000*bounds[1])+1,'times 1/10000')
    assert bounds[1]<Q(1,10)
    return bounds[0]


if __name__ == '__main__':
    verify()
    check_obstruction()
    assert check_scaling(4,5,(12,6,2,0)) == Q(6474030401,6821288250)
    assert check_scaling(5,6,(22,8,0,0,0)) == Q(60570200881,43612536240) > 1
