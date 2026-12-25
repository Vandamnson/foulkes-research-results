"""Compute the coefficient functional in two variable frame directions.
Use exact integer coefficients, and evaluate the symmetric tensor norm over Q.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb

I = {(0, 0): 1}


def add(a, b, s=1):
    for i, v in b.items():
        a[i] = a.get(i, 0)+s*v
        if not a[i]:
            del a[i]
    return a


def mul(a, b):
    out = {}
    for (i, j), c in a.items():
        for (u, v), e in b.items():
            ix = i+u, j+v
            out[ix] = out.get(ix, 0)+c*e
    return {k: c for k, c in out.items() if c}


def determinant(columns):
    # Reorder the columns by support. The final normalization removes the sign.
    states = {0: I}
    # Group intersecting supports, then prune unfillable rows.
    left = columns[:]
    seen = set()
    ordered = []
    while left:
        pos = min(range(len(left)), key=lambda i: (
            len(set(left[i])-seen), len(left[i])))
        col = left.pop(pos)
        seen.update(col)
        ordered.append(col)
    future = [0]
    for col in reversed(ordered):
        future.append(future[-1] | sum(1 << i for i in col))
    full = (1 << len(columns))-1
    assert future.pop() == full
    for col in ordered:
        required = full ^ future.pop()
        nxt = {}
        for mask, p in states.items():
            for i, q in col.items():
                if mask >> i & 1 or required & ~(mask | (1 << i)):
                    continue
                s = (-1)**((mask >> i).bit_count())
                add(nxt.setdefault(mask | (1 << i), {}), mul(p, q), s)
        states = {m: v for m, v in nxt.items() if v}
    return states[(1 << len(columns))-1]


def expansion(col):
    # z0=x0+X*x1, z1=x1+Y*x0, and all remaining columns fixed
    r, s = col.count(0), col.count(1)
    tail = tuple(i for i in col if i >= 2)
    for i in range(r+1):
        for j in range(s+1):
            t = (0,)*(r-i+j)+(1,)*(s-j+i)+tail
            yield t, {(i, j): comb(r, i)*comb(s, j)}


def coefficient(cols, selected, derivative):
    mat = []
    for c in cols:
        vec = {}
        for t, f in expansion(c):
            if t in selected:
                add(vec.setdefault(selected[t], {}), f)
            if derivative:
                # derivative at p_i=(1,i+1), equivalent to rescaling row two
                for l in set(t):
                    u = list(t)
                    u.remove(l)
                    if len(set(u)) != 1:
                        continue
                    add(vec.setdefault(2*l, {}), f, t.count(l)*(u[0]+1))
                    add(vec.setdefault(2*l+1, {}), f, -t.count(l))
        mat.append({i: z for i, z in vec.items() if z})
    return determinant(mat)


def test(d, H, E, L, balanced=False):
    theta = [(i,)*(d-1) for i in range(d)]
    more = [p for p in combinations_with_replacement(range(d), d-1)
            if len(set(p)) > 1]
    t = d**2-d-2
    if balanced:
        assert (t-d) % 2 == 0
        for mon in more:
            other = tuple(sorted(1-i if i < 2 else i for i in mon))
            if mon < other:
                theta += [mon, other]
            if len(theta) == t:
                break
    else:
        theta += more[:t-d]
    assert len(theta) == t
    qs = [tuple(sorted((i,)*d+(j,))) for i in range(d) for j in range(d)]
    assert len(set(qs)) == d*d
    th = coefficient(theta, {t: i for i, t in enumerate(theta)}, False)
    q = coefficient(qs, {t: i for i, t in enumerate(qs) if i >= 2*d}, True)
    B = mul(th, q)
    assert abs(B[0, 0]) == (d+1)**2
    degrees = Counter(i for mon in theta+qs for i in mon)
    R = []
    for h in range(d):
        R.append([{}, {}])
        for mon, p in expansion((h,)*d):
            if len(set(mon)) == 1:
                add(R[h][0], p)
                add(R[h][1], p, mon[0]+1)
    C = I
    for is_v, n in ((True, H), (False, E)):
        for l in range(n):
            h = l % d
            j = (h+1) % d
            c = add(mul(R[h][0], R[j][1]), mul(R[h][1], R[j][0]), -1)
            degrees[h] += d
            degrees[j] += d
            if is_v:
                c = mul(c, mul(R[h][0], R[h][0]))
                degrees[h] += 2*d
            C = mul(C, c)
    phi = mul(B, C)
    norm2 = []
    for length in (0, L):
        a, b = [degrees[i]+length*(d-1) for i in (0, 1)]
        err = sum(Fraction(c*c, comb(a, i)*comb(b, j)*phi[0, 0]**2)
                  for (i, j), c in phi.items() if i+j)
        norm2.append(err)
    assert norm2[0] > norm2[1] > 0
    assert norm2[1] < Fraction(1, 1000)
    if balanced:
        # In two equal column powers the determinant line is the alternating
        # sum, with binomial coefficients, of opposite-weight monomials.
        assert a == b
        quotient = sum(Fraction((-1)**i*c, comb(a, i)*phi[0, 0])
                       for (i, j), c in phi.items() if i == j)
        assert abs(quotient-1) < Fraction(1, 10)
        print("d", d, "equal column degree", a,
              "normalized determinant pairing %.9f" % quotient)
        return
    print(f"d={d} H={H} E={E} terms={len(phi)} L={L}",
          "squared errors %.6g -> %.6g" % tuple(norm2))


for dim in (4, 5, 6, 8, 10, 12):
    test(dim, 2*dim+1, dim-1, 32*dim*dim)
for dim in (4, 6, 8, 10, 12):
    test(dim, 2*dim, dim, 32*dim*dim, True)
