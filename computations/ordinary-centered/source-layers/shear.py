"""An exact example for the two new shear columns. Standard library only."""
from itertools import permutations, combinations
from math import comb
from random import Random


# q=16 columns with one transverse row. Select two ordinary labels and
# take eight copies of each column. Use the sum over unordered pairs.
a, b, q, x, m = 14, 15, 16, 9, 12
r, R = q - a, 6
h, h0 = 4, 3
assert h + h0 + r == x
assert a - R - r > h and a - q + R > h0 and 8 + 2 < a
labels = tuple(range(b-1))
exps = [(i, j) for i in range(R+1) for j in range(r+1)]
parts = {d: [(i, j, comb(d, i)*comb(d-i, j)) for i, j in exps if i+j <= d]
         for d in [8, 16]}
reverse = [exps.index((R-i, r-j)) for i, j in exps]
assert len(exps) == len(parts[8]) == len(parts[16])


def elementary(v, degree):
    e = [1] + [0]*degree
    for z in v:
        for j in range(degree, 0, -1):
            e[j] += e[j-1]*z
    return e[degree]


def ordered(s, z, y, o):
    ordinary = [i for i in labels if i not in (y, o)]
    mark = elementary((s[y]-s[i] for i in ordinary), h)
    mark *= elementary((s[o]-s[i] for i in ordinary), h0)
    if not mark:
        return 0
    # After y* -> y* + d o* + t sigma each complementary determinant is
    # A + d B + t C. The coefficient d^R t^r implements both operations.
    total, diag = [0]*len(exps), 0
    for k in ordinary:
        A, B = z[k]-z[o], z[y]-z[k]
        C = (s[y]-s[o])*A - (s[k]-s[o])*(z[y]-z[o])
        for t, (i, j, coeff) in enumerate(parts[8]):
            total[t] += coeff * A**(8-i-j) * B**i * C**j
        diag += comb(16, R)*comb(16-R, r)*A**(16-R-r)*B**R*C**r
    f = sum(total[i]*total[j] for i, j in enumerate(reverse)) - diag
    assert f % 2 == 0
    return mark*(f//2)


def full(s, z):
    return sum(ordered(s, z, y, o) for y, o in permutations(labels, 2))


def difference(values):
    n = len(values)-1
    return sum((-1)**(n-i)*comb(n, i)*v for i, v in enumerate(values))


def vary(s, z, site, degree, scale_s, scale_z):
    for t in range(degree+1):
        ss, zz = s[:], z[:]
        if scale_s:
            ss[site] *= t
        if scale_z:
            zz[site] *= t
        yield ss, zz


def top_s(s, z, y, o):
    # The degree in s_y is <= h+r. In that leading coefficient the
    # degree in s_o is <= h0, by the marked powers argument.
    from math import factorial
    outer = []
    for j in range(h0+1):
        v = s[:]
        v[o] = j
        row = []
        for k in range(h+r+1):
            v[y] = k
            row.append(full(v, z))
        outer.append(difference(row))
    lead, denom = difference(outer), factorial(h+r)*factorial(h0)
    assert lead % denom == 0
    return lead//denom


def expected(z, y, o):
    total = 0
    for i, j in combinations((k for k in labels if k not in (y, o)), 2):
        for t in range(R+1):
            total += (comb(8, t) * comb(8, R-t)
                      * (z[i]-z[o])**(8-t) * (z[y]-z[i])**t
                      * (z[j]-z[o])**(8-R+t) * (z[y]-z[j])**(R-t))
    return comb(m, h)*comb(m, h0)*comb(q-R, r)*total


def weights(n, cap, B, C):
    # m[(i,j,l)] counts multisets at l sites, with letter totals i,j.
    m0 = {(0, 0, 0): 1}
    for i in range(cap+1):
        for j in range(cap+1-i):
            if not i+j:
                continue
            for (u, v, l), count in tuple(m0.items()):
                for multiplicity in range(1, n-l+1):
                    p, t = u+i*multiplicity, v+j*multiplicity
                    if p > B+1 or t > C:
                        break
                    key = (p, t, l+multiplicity)
                    m0[key] = m0.get(key, 0) + count
    # Pad with the pure first letter. Remove the Weyl denominator shift.
    ans = 0
    for p in permutations((2, 1, 0)):
        # The descending shift (2,1,0) has positive sign.
        inv = sum(p[i] < p[j] for i, j in combinations(range(3), 2))
        i, j = B+1-p[1], C-p[2]
        ans += (-1)**inv * sum(m0.get((i, j, l), 0) for l in range(n+1))
    return ans


def main():
    rng = Random(9781)
    s = [rng.randrange(-11, 14) for _ in labels]
    z = [rng.randrange(-9, 14) for _ in labels]
    y, o = 3, 8
    v = full(s, z)
    assert v
    assert v == full([c-17 for c in s], [w+6 for w in z])
    order = list(labels)
    rng.shuffle(order)
    assert v == full([s[i] for i in order], [z[i] for i in order])
    assert full([3*c for c in s], [2*w for w in z]) == 3**x * 2**q * v
    samples = [full(s, [w+t*c for w, c in zip(z, s)]) for t in range(q+1)]
    assert all(difference(samples[j:j+a+2]) == 0 for j in range(q-a))
    # After shear, every C is unchanged and only 14 ordinary factors
    # remain. Before imposing that fact a degree up to 16 is possible.
    assert difference(samples) == 0
    for i in (0, y, o):
        # Input at a site has degree <= 16+9 before exclusions.
        samples = [full(ss, zz) for ss, zz in vary(s, z, i, q+x, True, True)]
        assert all(difference(samples[j:j+a+1]) == 0 for j in range(q+x-a+1))
    assert top_s(s, z, y, o) == expected(z, y, o) != 0
    print("14 affine sites, 182 ordered mark pairs, 66 ordinary pairs per choice")
    print("invariance, degrees, strict site cap, shear and recovery at powers (6,3) passed")
    # At z_y=z_o all returns are diagonal.
    z[y] = z[o]
    val = top_s(s, z, y, o)
    raw = sum((z[i]-z[o])**8*(z[j]-z[o])**8
              for i, j in combinations((k for k in labels if k not in (y, o)), 2))
    factor = comb(m, h)*comb(m, h0)*comb(q-R, r)*(-1)**R*comb(q, R)
    assert val == expected(z, y, o) == factor*raw != 0
    print("diagonal factor =", factor)
    B = a+x
    s0, t0 = weights(a, b, B, q), weights(b, a, B, q)
    t1 = weights(b, a-1, B, q)
    assert 0 < s0 <= t0 and t0-t1 >= 1
    print("lambda =", (a*b-B-q, B, q), "S =", s0, "T =", t0)
    print("target increment at fixed site count =", t0-t1)


if __name__ == "__main__":
    main()
