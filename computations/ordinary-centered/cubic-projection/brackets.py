"""Direct projection tests with binary inputs and ternary determinants."""
from itertools import permutations
from collections import defaultdict

P = 10009
assert all(P % j for j in range(2, 101))


def binary(m):
    weights = [1]
    for r in m:
        new = [0]*(len(weights)+r)
        for i, v in enumerate(weights):
            for j in range(r+1):
                new[i+j] += v
        weights = new
    q = sum(m)//2
    return weights[q]-weights[q-1]


def tableaux(content, width):
    # Place equal entries at the ends of rows, in a horizontal strip.
    def step(i, rows):
        if i == len(content):
            yield tuple(zip(*rows))
            return
        x, y, z = rows
        k = content[i]
        for a in range(min(width-len(x), k)+1):
            for b in range(min(len(x)-len(y), k-a)+1):
                c = k-a-b
                if c <= len(y)-len(z):
                    yield from step(i+1, (x+(i,)*a, y+(i,)*b, z+(i,)*c))
    yield from step(0, ((), (), ()))


def expand(tab, m, c):
    # Retain prescribed powers of z. Index x and z monomials by base 32.
    n = len(m)
    state = {0: 1}
    for col in tab:
        nxt = defaultdict(int)
        terms = []
        for x, y, z in permutations(col):
            s = 1 if (x < y < z or y < z < x or z < x < y) else -1
            terms.append((x, y, z, s, (1 << (5*x)) + (1 << (5*(z+n)))))
        for key, value in state.items():
            for x, y, z, s, add in terms:
                if (key >> (5*(z+n))) & 31 >= c[z]:
                    continue
                if (key >> (5*x)) & 31 >= m[x] or m[y] == 0:
                    continue
                nxt[key+add] += s*value
        state = {i: v for i, v in nxt.items() if v}
    return {k: v % P for k, v in state.items() if v % P}


def check(m, c, p):
    # p=0 projects the marker and auxiliary determinant together.
    # p=1 uses the extra z remaining in the two exterior pairs.
    need = binary(m)
    assert sum(m) == 2*(sum(c)+p)
    m, c = m+(0,)*p, c+(1,)*p
    degrees = tuple(x+y for x, y in zip(m, c))
    assert max(degrees) < 32
    basis = {}
    tested = 0
    for tab in tableaux(degrees, sum(m)//2):
        tested += 1
        col = expand(tab, m, c)
        while col:
            i = min(col)
            if i not in basis:
                v = pow(col[i], -1, P)
                basis[i] = {j: x*v % P for j, x in col.items()}
                break
            s = col[i]
            for j, v in basis[i].items():
                t = (col.get(j, 0)-s*v) % P
                if t:
                    col[j] = t
                else:
                    col.pop(j, None)
        if len(basis) == need:
            break
    print('p', p, 'm', m, 'z', c, 'tested', tested, 'rank', len(basis), 'dimension', need)
    return len(basis), need


if __name__ == '__main__':
    for k, v in zip((2, 4, 6), ((0, 1), (1, 3), (15, 15))):
        assert check((2,)*k, (1,)*k, 0) == v
    for k, v in zip((2, 4, 6), ((0, 1), (6, 6), (40, 40))):
        assert check((4,)+(2,)*k, (1,)*(k+1), 1) == v
    assert check((3, 2, 2, 2, 2, 1), (1,)*6, 0) == (12, 12)
    assert check((4, 2, 2, 2, 2), (2,)+(1,)*4, 0) == (3, 6)
