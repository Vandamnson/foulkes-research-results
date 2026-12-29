"""All collapse maps on a finite family of nonmonomial quotient tests over F_2.

For every coordinate row separately, different columns multiply to zero,
all squares are equal, and all cubes are zero.  Each row has basis
1, the individual variables and one common square.  Column groups can
have several children.  Compare evaluation maps on entire vector spaces
of polynomials, including cancellations.
"""
from itertools import product, combinations_with_replacement


def basis_value(labels):
    if not labels:
        return -1
    if len(labels) == 1:
        return labels[0]
    if len(labels) == 2 and labels[0] == labels[1]:
        return -2
    return None


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length()-1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def system(sizes, r):
    roots = range(len(sizes))
    parent = list(roots) + [i for i, k in enumerate(sizes) for _ in range(k)]
    m = len(parent)
    assignments = list(product((0, 1), repeat=len(sizes)))
    maps = [dict() for _ in assignments]
    # The maps preserve the degree in each row, and a degree above
    # two in any row vanishes in every assignment.
    choices = [w for d in range(3)
               for w in combinations_with_replacement(range(m), d)]
    for col, word in enumerate(product(choices, repeat=r)):
        for mask, table in zip(assignments, maps):
            values = []
            for letters in word:
                labels = [parent[j] if mask[parent[j]] else j for j in letters]
                result = basis_value(labels)
                if result is None:
                    break
                values.append(result)
            else:
                key = tuple(values)
                table[key] = table.get(key, 0) | (1 << col)
    last = list(maps[-1].values())
    for b in range(len(sizes)+1):
        rows = [v for mask, table in zip(assignments, maps) if sum(mask) <= b
                for v in table.values()]
        if rank(rows + last) == rank(rows):
            return b, len(choices)**r
    raise AssertionError('full collapse must be included')


def check():
    for r in (1, 2, 3):
        systems = monomials = 0
        for shape in ((1,), (2,), (1, 1), (1, 2), (2, 2), (1, 1, 1),
                      (2, 1, 1), (1, 1, 1, 1), (1, 2, 3, 1)):
            if r == 3 and sum(shape) > 4:
                continue
            holds, size = system(shape, r)
            # The monomial exhibiting sharpness uses a different row
            # at each of min(r, number of roots) different groups.
            assert holds == min(r, len(shape)), (r, shape, holds)
            systems += 1
            monomials += size
        print('rows', r, 'shapes', systems, 'source monomials', monomials)


if __name__ == '__main__':
    check()
