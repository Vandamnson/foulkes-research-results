"""Exact adjugate, span, and polarized bracket tests in small dimensions."""
from itertools import combinations, combinations_with_replacement, product
from random import Random

rng = Random(29122026)


def det(rows):
    a = [list(row) for row in rows]
    n = len(a)
    if not n:
        return 1
    sign = last = 1
    for i in range(n-1):
        if not a[i][i]:
            j = next((j for j in range(i+1, n) if a[j][i]), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign *= -1
        for j in range(i+1, n):
            for k in range(i+1, n):
                p = a[i][i]*a[j][k] - a[i][k]*a[j][i]
                assert p % last == 0
                a[j][k] = p // last
        last = a[i][i]
    return sign*a[-1][-1]


def adj(a):
    n = len(a)
    return [[(-1)**(i+j)*det([row[:i]+row[i+1:] for row in a[:j]+a[j+1:]])
             for j in range(n)] for i in range(n)]


def mul(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def quadratic(a, v):
    return sum(x*y for x, y in zip(mul(a, v), v))


def span_test(m):
    n = m+1
    l = [[(int(i == j)*(i+1) if i >= j else 0) + (i > j)*(j+1)
          for j in range(m)] for i in range(m)]
    a = [[sum((-1)**k*l[i][k]*l[j][k] for k in range(m))
          for j in range(m)] for i in range(m)]
    delta = det(a)
    assert delta
    inv_num = adj(a)
    units = [[int(i == j) for i in range(m)] for j in range(m)]
    vectors = [[0]*m] + units + [[-t for t in e] for e in units]
    vectors += [[x+y for x, y in zip(v, w)] for v, w in combinations(units, 2)]
    data = []
    for v in vectors:
        b = [[0]+v] + [[w]+row for w, row in zip(v, a)]
        adj_b = adj(b)
        u = mul(inv_num, v)
        assert adj_b[0] == [delta] + [-w for w in u]
        for i, j in product(range(m), repeat=2):
            assert adj_b[i+1][j+1]*delta == (
                u[i]*u[j] - quadratic(inv_num, v)*inv_num[i][j])
        data.append([adj_b[i][j] for i, j in combinations_with_replacement(range(n), 2)])
    assert len(data) == n*(n+1)//2
    assert bool(det(data)) == (m > 1)
    return len(data)


def test_polarization(n):
    # Inclusion-exclusion extracts the coefficient of all n-1 parameters
    # in an adjugate quadratic, whose total degree is n-1.
    count = nonzero = 0
    for _ in range(12):
        c, *rows = [[rng.randint(-3, 3) for j in range(n)] for _ in range(n)]
        value = 0
        for bits in product((0, 1), repeat=n-1):
            included = [row for row, take in zip(rows, bits) if take]
            a = [[sum(v[i]*v[j] for v in included) for i in range(n)] for j in range(n)]
            value += (-1)**bits.count(0)*quadratic(adj(a), c)
        assert value == det([c]+rows)**2
        count += 1
        nonzero += bool(value)
    return count, nonzero


if __name__ == '__main__':
    for m in range(1, 10):
        print('core', m, 'quadratic tests', span_test(m), 'full rank', m >= 2)
    for r in range(3, 7):
        print('rank', r, 'polarizations, nonzero', *test_polarization(r))
