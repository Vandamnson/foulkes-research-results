"""Square-zero checks of both ways of prepending columns."""
from collections import Counter
from itertools import permutations, product
from math import factorial, prod

from corrections import invariant
from marks import determinant, multiply


def sum_polys(polys):
    result = Counter()
    for v in polys:
        result.update(v)
    return {k: v for k, v in result.items() if v}


def mult_polys(polys):
    result = {0: 1}
    for v in polys:
        result = multiply(result, v)
    return result


def single(g, q):
    # Bit i + g*j is the mark on position j in color i, with c at j=0.
    def bit(i, j):
        return 1 << (i+g*j)

    actual = mult_polys({bit(i, j): 1, bit(i, 0): -1}
                        for i in range(g) for j in range(1, q+1))
    expected = {}
    full = (1 << (g*(q+1)))-1
    for donors in product(range(q+1), repeat=g):
        mask = full ^ sum(bit(i, j) for i, j in enumerate(donors))
        expected[mask] = (-1)**sum(bool(j) for j in donors)
    assert actual == expected
    if q:
        # Test the Cramer factor in the quotient in which the outside
        # terms vanish, using the columns of a q-row Vandermonde matrix.
        cols = tuple(tuple((i+1)**h for h in range(q)) for i in range(q+1))
        cofs = [(-1)**i*determinant(cols[:i]+cols[i+1:]) for i in range(q+1)]
        e = [[sum(v*(i+2)**k for k, v in enumerate(col))*cofs[j]
              for j, col in enumerate(cols)] for i in range(g)]
        assert all(sum(row) == 0 for row in e)
        total = 0
        for mask, coeff in actual.items():
            total += coeff*prod(e[i][j] for i in range(g)
                                for j in range(q+1) if not mask & bit(i, j))
        assert total == 2**g*prod(row[0] for row in e) != 0
    return len(actual)


def passive():
    # Polarize J on Sym^4 by averaging over assignments, retaining square-zero
    # marks in the actual fourth powers at all old arguments.
    J = invariant(4)
    g = 3
    for full in range(4):
        def arg(j, m):
            if j < full:
                return {0: 1} if m == (j+1,)*4 else {}
            marks = [i-1 for i in m if i]
            if len(set(marks)) < len(marks):
                return {}
            mask = sum(1 << (3*j+i) for i in marks)
            return {mask: factorial(4)//factorial(4-len(marks))}

        H = sum_polys(multiply({0: v/factorial(4)},
                               mult_polys(arg(j, m) for j, m in enumerate(order)))
                      for seq, v in J.items() for order in permutations(seq))
        if full == 0:
            assert H == {4095: 24**4}
        elif full < g:
            assert not H
        else:
            assert H and all(mask == 0 for mask in H)
        for i in range(g):
            # Only old labels are used in w, by the reserved occurrences.
            squared = {1 << (3*j+i): j+1 for j in range(full, 4)}
            assert not mult_polys([H, squared, squared])
        print('rank-4 block, full hits', full, 'coefficients',
              [(k, str(v)) for k, v in sorted(H.items())])


def paired(g):
    H = mult_polys({1 << (i+g*j): 1, 1 << (i+g*(1-j)): -1}
                   for i in range(g) for j in (0, 1))
    assert H == {(1 << (2*g))-1: 2**g}
    for i in range(2*g):
        assert not multiply(H, {1 << i: 1})


if __name__ == '__main__':
    total = sum(single(g, q) for g, q in product(range(3, 7), range(5)))
    print('single-column assignments checked', total)
    passive()
    for g in range(3, 81):
        paired(g)
    print('paired blocks, 3 <= g <= 80 verified')
