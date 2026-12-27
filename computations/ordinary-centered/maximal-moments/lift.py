"""Test the original determinant quotient directly on scalar generators.
All arithmetic is integral. No collision or moment reduction is used.
"""
from random import Random
from coefficients import profiles
from direct import det
from frames import solve_rank

assert __debug__


def times(p, q):
    ans = {}
    for x, a in p.items():
        for y, b in q.items():
            if not x & y:
                ans[x | y] = ans.get(x | y, 0) + a*b
    return {x: a for x, a in ans.items() if a}


def multiply(factors):
    ans = {0: 1}
    for p in factors:
        ans = times(ans, p)
    return ans


def mixed(receiving, donors, shapes):
    # Work modulo the squares of the a scalar parameters.
    # A minor has no terms involving two replacements by the receiver.
    n = len(donors)
    elementary = [{0: 1}]+[{} for _ in range(n)]
    for j, v in enumerate(donors):
        sign = (-1)**j
        base = donors[:j]+donors[j+1:]
        minor = {0: sign*det(base)}
        for k in range(n):
            if j != k:
                pos = k-int(k > j)
                minor[1 << k] = sign*det(base[:pos]+[receiving]+base[pos+1:])
        c = times(minor, {0: v[0], 1 << j: receiving[0]})
        for h in range(j+1, 0, -1):
            for mask, value in times(c, elementary[h-1]).items():
                elementary[h][mask] = elementary[h].get(mask, 0)+value
    assert not any(elementary[1].values())
    return [multiply(elementary[j] for j in shape).get((1 << n)-1, 0)
            for shape in shapes]


def verify(a):
    rng = Random(101*a)
    shapes = list(profiles(a, 2))
    table = []
    for _ in range(len(shapes)):
        columns = [[rng.randrange(-3, 4) for k in range(a-1)] for i in range(a+1)]
        # Use a linear relation on the first a of the a+1 columns.
        b = [(-1)**i*det(columns[:i]+columns[i+1:a]) for i in range(a)]
        assert any(b)
        for k in range(a-1):
            assert sum(c*v[k] for c, v in zip(b, columns)) == 0
        row = [0]*len(shapes)
        for i, c in enumerate(b):
            if not c:
                continue
            out = mixed(columns[i], columns[:i]+columns[i+1:], shapes)
            for j, value in enumerate(out):
                row[j] += (-1)**i*c*value
        table.append(row)
    rank = solve_rank(table)
    assert rank == len(shapes)
    print('a', a, 'direct quotient rank', rank, 'columns', len(shapes),
          'determinant digits', len(str(abs(det(table)))))


if __name__ == '__main__':
    verify(7)
    verify(9)
