"""Integer checks of the two coefficient determinants and the alternations."""
from collections import Counter
from itertools import permutations, product, combinations
from math import prod
from random import Random


def sign(p):
    return (-1)**sum(i > j for i, j in combinations(p, 2))


def det(columns):
    """Division-free expansion by permutations, with subset accumulation."""
    n = len(columns)
    coeff = {0: 1}
    for col in columns:
        assert len(col) == n
        out = Counter()
        for mask, v in coeff.items():
            for j, c in enumerate(col):
                if c and not mask >> j & 1:
                    out[mask | (1 << j)] += (-1)**((mask >> j).bit_count()) * c * v
        coeff = out
    return coeff.get((1 << n)-1, 0)


def binary(*letters):
    out = [1]
    for a, b in letters:
        out = [a*x+b*y for x, y in zip(out+[0], [0]+out)]
    return out


def selected(group, marks, degree):
    """Coefficient of exactly the marks in this column of linear factors."""
    basis = [(i, j) for i in range(degree, -1, -1) for j in range(degree-i+1)]
    coeff = Counter()
    for choice in product(range(3), repeat=degree):
        chosen = [v for (v, _), j in zip(group, choice) if j == 0]
        if len(chosen) == len(marks) and set(chosen) == set(marks):
            coeff[choice.count(0), choice.count(2)] += prod(
                q[j-1] for (_, q), j in zip(group, choice) if j)
    return [coeff[b] for b in basis]


def bracket(a, b):
    return a[0]*b[1]-a[1]*b[0]


def check_blocks(R):
    tested = Counter()
    for _ in range(60):
        z = [tuple(R.randrange(-4, 5) for _ in range(2)) for i in range(20)]
        # The leading column supplies X^d. Every other label is private.
        for d in (2, 3):
            m = 5 if d == 2 else 9
            cols = [[1]+[0]*m]
            for i in range(m):
                factors = [(i, z[i])]*2
                marks = [i] if i < m-(d+1) else []
                if d == 3:
                    factors += [(i+9, z[i+9])]
                    if i < 2:
                        marks += [i+9]
                col = selected(factors, marks, d)
                assert not col[0]
                cols.append(col)
            if d == 2:
                a, b, c = z[2:5]
                expected = -8 * bracket(z[0], z[1]) * bracket(a, b)*bracket(b, c)*bracket(c, a)
            else:
                expected = 32 * bracket(z[0], z[1])
                expected *= det([binary(z[i], z[i+9]) for i in range(2, 5)])
                expected *= det([binary(z[i], z[i], z[i+9]) for i in range(5, 9)])
            assert det(cols) == expected, (d, det(cols), expected)
            tested[d] += int(expected != 0)
    assert min(tested.values()) > 10
    print("60 column expansions at each degree, nonzero", sorted(tested.items()))


def check_alt():
    # In the chart (1,t_i), integer interpolation of degree two in
    # a,b,c,d and degree one in the four auxiliary vectors.
    count = 0
    for z in product([(1, i) for i in range(3)], repeat=4):
        a, b, c, d = z
        A = (bracket(a, b)*bracket(c, d))**2
        B = (bracket(a, c)*bracket(b, d))**2
        C = (bracket(a, d)*bracket(b, c))**2
        for w in product([(1, 0), (0, 1)], repeat=4):
            got = 0
            for p in permutations((0, 1)):
                for q in permutations((2, 3)):
                    got += sign(p)*sign(q)*det([binary(x, x, w[j]) for x, j in zip(z, p+q)])
            assert got == bracket(*w[:2])*bracket(*w[2:])*(-4*A+2*B+2*C)
            count += 1
    print("alternation interpolation grid", count)


if __name__ == "__main__":
    check_blocks(Random(743209))
    check_alt()
