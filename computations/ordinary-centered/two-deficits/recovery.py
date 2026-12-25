"""Compare the signed map and the two recoveries jointly at gap one."""
from itertools import combinations_with_replacement, permutations
from collections import Counter
from fractions import Fraction


def rank(columns):
    pivots = {}
    for col in columns:
        a = {i: Fraction(x) for i, x in col.items() if x}
        while a:
            i = min(a)
            v = a[i]
            if i not in pivots:
                pivots[i] = {j: x/v for j, x in a.items()}
                break
            for j, x in pivots[i].items():
                y = a.get(j, 0)-v*x
                if y:
                    a[j] = y
                else:
                    a.pop(j, None)
    return len(pivots)


def sign(s):
    return (-1)**sum(x > y for i, x in enumerate(s) for y in s[i+1:])


def permute(v, pi):
    return ''.join(sorted(''.join(pi['xyzw'.index(x)] for x in v)))


def columns(E, delta, extra):
    # Two regular columns, G(z)=z0*(z0+z1), and up to one extra quadratic.
    # x,y,z are the three core letters and w is a further letter.
    h = 4
    N = 2*h+E-delta
    for move in range(2+delta):  # last position is a possible auxiliary letter
        for c in 'xyw':
            for aux in ([''] if not delta else (['z'] if move == 2 else ['x', 'y'])):
                for q in (['xx', 'xy', 'yy'] if extra else ['']):
                    for words in combinations_with_replacement(range(6), N-int(move != 2)):
                        parts = [''.join('xyw'[j % 3] for j in words if j//3 == i)
                                 for i in range(2)]
                        w = c+aux+q+''.join(parts)
                        if w.count('x') != h+extra or w.count('y') != h+extra:
                            continue
                        if w.count('w') != E:
                            continue
                        rev = 'yxzw'
                        v = (c, aux, q)+tuple(parts)
                        if v >= tuple(permute(word, rev) for word in v):
                            continue
                        A, R = Counter(), Counter()
                        for pi, s in (('xyzw', 1), (rev, -1)):
                            letter, a, b, d0, d1 = [permute(word, pi) for word in v]
                            rec = [d0, d1, a]
                            if move < 2:
                                rec[move] += letter
                            else:
                                rec[2] = letter
                            if move < 2 or letter != 'w':
                                R[(1, b)+tuple(''.join(sorted(x)) for x in rec)] += s
                            for z0, z1 in (('zz', ''), ('z', 'z')):
                                piece = [d0+z0, d1+z1]
                                if move < 2:
                                    piece[move] += 'z'
                                for sigma in permutations('xyz'):
                                    order = ''.join(sigma)+'w'
                                    wedge = [permute(x, order) for x in ('z', letter)]
                                    key = (0, ''.join(sorted(wedge)))+tuple(
                                        permute(x, order) for x in piece+[a, b+'z'*extra])
                                    A[key] += s*sign(sigma)*sign(wedge)
                        yield A, R


if __name__ == '__main__':
    for E, delta, extra in ((0, 0, 0), (1, 0, 1), (0, 1, 0), (1, 1, 0), (2, 1, 1)):
        pairs = list(columns(E, delta, extra))
        m = rank(A for A, R in pairs)
        r = rank(R for A, R in pairs)
        j = rank(dict(A) | dict(R) for A, R in pairs)
        print('E aux additional', E, delta, extra, 'columns', len(pairs),
              'signed', m, 'recovery', r, 'stacked', j)
        assert j == m and 0 < r <= m < len(pairs)
