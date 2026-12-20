"""Test the dimension argument with correlated blocks and a projected dual."""
from itertools import product
from random import Random
from eliminate import dot, lin, null, rank

rng = Random(47)


def integer():
    return rng.randrange(-2, 3)


def operators():
    # b^* on two three-dimensional summands and one two-dimensional one.
    # The first two summands use the *same* skew matrix. The last block
    # sends (u,v) to (a*u+b*v,0), using the same a,b as before.
    for a, b, c in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        mat = ((0, a, b), (-a, 0, c), (-b, -c, 0))
        yield (mat, mat, ((a, b), (0, 0)))


def apply(blocks, vec):
    i = 0
    out = []
    for rows in blocks:
        n = len(rows[0])
        out.extend(dot(r, vec[i:i+n]) for r in rows)
        i += n
    return out


def spans():
    count = [0, 0]
    tight = [0, 0]
    for mode in (0, 1):
        n = 6+2*mode
        for k in range(n+1):
            for _ in range(9):
                u = [[integer() for _ in range(n)] for _ in range(k)]
                imgs = [apply(b[:2+mode], v) for b in operators() for v in u]
                loss = rank(u)-(rank(imgs) if imgs else 0)
                assert loss <= mode
                tight[mode] += int(loss == mode)
                count[mode] += 1
        assert tight[mode]
    print("correlated direct sums", count, "attaining the bounds", tight)
    # Each single choice is singular in dimension three. Check the ranks
    # and the obstruction given by the full two-dimensional summand.
    mats = [b[0] for b in operators()]
    for abc in product(range(-2, 3), repeat=3):
        rows = [lin(abc, list(group), 3) for group in zip(*mats)]
        assert rank(rows) == (2 if any(abc) else 0)
    for b in operators():
        assert b[-1][1] == (0, 0)
    print("125 skew combinations, 124 of rank two and one zero")


def compression():
    # O is the intersection of an annihilator with one coordinate block,
    # not its projection. Force some vectors to be entirely in that block.
    count = strict = 0
    for n in (6, 9, 12):
        for t in (1, 4):
            for r in range(1, n+1):
                rows = [[integer() if j < t or i else 0
                         for j in range(n)] for i in range(r)]
                solutions = null(rows, n)
                annihilator = null([v[:t] for v in solutions], t)
                coeffs = null([list(group) for group in zip(*(v[t:] for v in rows))], r)
                meet = [lin(c, [v[:t] for v in rows], t) for c in coeffs]
                assert rank(annihilator+meet) == rank(annihilator) == rank(meet)
                strict += rank([v[:t] for v in rows]) > rank(meet)
                count += 1
    assert strict
    print("projected annihilator tests", count, "strict intersection vs projection", strict)


if __name__ == "__main__":
    spans()
    compression()
