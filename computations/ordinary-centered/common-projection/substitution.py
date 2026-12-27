"""Compare the two receiver formulas using separate integer calculations."""
from math import factorial
from random import Random

assert __debug__


def det(A):
    M = [list(row) for row in A]
    if not M:
        return 1
    n = len(M)
    prev, sign = 1, 1
    for i in range(n-1):
        if not M[i][i]:
            u = next((j for j in range(i+1, n) if M[j][i]), None)
            if u is None:
                return 0
            M[i], M[u] = M[u], M[i]
            sign *= -1
        for j in range(i+1, n):
            for k in range(i+1, n):
                M[j][k], rem = divmod(M[i][i]*M[j][k]-M[j][i]*M[i][k], prev)
                assert not rem
        prev = M[i][i]
    return sign*M[-1][-1]


def frame(m, h, rng):
    C = [[int(i == j) for j in range(m)] for i in range(m)]
    B = [row[:] for row in C]
    for _ in range(5*m):
        i, j = rng.sample(range(m), 2)
        sign = rng.choice([-1, 1])
        C[i] = [x+sign*y for x, y in zip(C[i], C[j])]
        for row in B:
            row[j] -= sign*row[i]
    for row in C:
        row.append(-sum(row))
    B = [row[m-h:] for row in B] + [[0]*h]
    for t in range(h):
        shift = rng.randrange(-5, 6)
        for row in B:
            row[t] += shift
    assert all(sum(C[i][j]*B[j][t] for j in range(m+1)) == int(i == m-h+t)
               for i in range(m) for t in range(h))
    c = [rng.randrange(1, 12) for _ in range(m+1)]
    w = [rng.randrange(-9, 10) for _ in range(m+1)]
    return C, B, c, w


def mul_linear(f, constant, linear):
    # Squarefree truncation of a product of affine factors.
    out = [constant*v for v in f]
    for j, l in enumerate(linear):
        bit = 1 << j
        for i, v in enumerate(f):
            if not i & bit:
                out[i+bit] += l*v
    return out


def actual(C, c, z, i, cols, blocks, powers, top, h):
    # Recover the old polynomial by replacing transverse columns with
    # the actual direction or coordinate columns. Use no inverse matrix.
    m = len(cols)
    fixed = [z]+[[int(s == m-h+j) for s in range(m)] for j in range(h)]
    f = [1]+[0]*((1 << m)-1)
    for slots, letters in blocks:
        sub = dict(zip(slots, letters))
        rows = [fixed[sub[j]] if j in sub else [v[t] for v in C]
                for j, t in enumerate(cols)]
        head = [v[i] for v in C]
        linear = [0 if j in sub else det(rows[:j]+[head]+rows[j+1:]) for j in range(m)]
        f = mul_linear(f, det(rows), linear)
    for j, count in enumerate(powers):
        for _ in range(count):
            f = mul_linear(f, c[cols[j]], [c[i] if k == j else 0 for k in range(m)])
    if top is not None:
        f = mul_linear(f, C[0][cols[top]], [C[0][i] if k == top else 0 for k in range(m)])
    return (-1)**i*f[-1]


def projected(C, W, c, i, cols, blocks, powers, top):
    # Multiply the homogeneous linear numerators from the rank-one
    # change of W. The exponent at i is implicit from total degree.
    m = len(cols)
    f = [1]+[0]*((1 << m)-1)
    for slots, letters in blocks:
        rows = [[W[cols[j]][l] for l in letters] for j in slots]

        def numerator(j):
            row = [W[j][l] for l in letters]
            return det(rows)-sum(det(rows[:u]+[row]+rows[u+1:]) for u in range(len(rows)))

        f = mul_linear(f, numerator(i), [numerator(j) for j in cols])
    result = 0
    for A in range(1 << m):
        coeff = 1
        for j, t in enumerate(cols):
            n = powers[j]
            b = C[0][t] if j == top else 1
            if A & (1 << j):
                coeff *= ((n*c[i]*c[t]**(n-1)*b if n else 0)
                          + (c[t]**n*C[0][i] if j == top else 0))
            else:
                coeff *= c[t]**n*b
        s = A.bit_count()
        derivative = factorial(s+2)*f[(1 << m)-1-A]
        result += (-1)**s*coeff*(derivative//factorial(s+2))
    return (-1)**(i*(m+3)+m)*det([v[1:] for v in C])**(m+2)*result


def trial(a, h, blocks, top, zpower, rng):
    m = a-2
    # Use complementary minors. Unused slots in the list of a
    # determinants correspond to empty minors on the chart.
    blocks = blocks + [((), ())]*(a-len(blocks))
    assert len(blocks) == a
    r = sum(0 in letters for _, letters in blocks)+zpower
    g = sum(len(letters) for _, letters in blocks)-r+zpower
    assert r % 2 and 3 <= r < a
    powers = [sum(j in slots for slots, _ in blocks)-(j == top) for j in range(m)]
    assert min(powers) >= 0
    C, B, c, w = frame(m, h, rng)
    tests = 0
    for i in range(m+1):
        cols = [j for j in range(m+1) if j != i]
        values = []
        for step in range(r+1):
            t = [v+step*(j == i) for j, v in enumerate(w)]
            z = [sum(u*v for u, v in zip(row, t)) for row in C]
            W = [[v]+row for v, row in zip(t, B)]
            left = actual(C, c, z, i, cols, blocks, powers, top, h)*z[0]**zpower
            right = projected(C, W, c, i, cols, blocks, powers, top)*z[0]**zpower
            assert left == right, (a, h, i, step, left, right)
            values.append(left)
            tests += 1
        assert len(set(values)) > 1
    print("a r g h =", a, r, g, h, "receivers =", m+1, "matches =", tests)


if __name__ == "__main__":
    rng = Random(70413)
    single = lambda j: ((j,), (0,))
    trial(7, 0, [single(j) for j in [0, 1, 2, 2, 4]], None, 0, rng)
    trial(7, 5, [single(j) for j in range(5)]+
          [(tuple(range(5)), tuple(range(1, 6)))]*2, None, 0, rng)
    trial(7, 2, [((0, 1), (1, 2)), ((0, 1, 2), (0, 1, 2)),
          single(2), single(3), single(4)], 0, 1, rng)
    trial(6, 2, [((1, 2), (1, 2)), ((1, 3), (0, 2)), single(0)], 1, 1, rng)
