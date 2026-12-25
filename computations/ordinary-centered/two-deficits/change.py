"""Direct check of the translation parameter using the quartic of ternary cubics."""
from itertools import permutations, product
from random import Random

R = Random(32107)
I = range(3)
pairs = tuple(product(I, repeat=2))
triples = tuple(product(I, repeat=3))


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


# The four permutations specify the three incoming letters at each vertex.
terms = []
for p in product(permutations(I), repeat=4):
    rows = [tuple(p[j][i-int(i > j)] for j in range(4) if j != i)
            for i in range(4)]
    s = sign(p[0])*sign(p[1])*sign(p[2])*sign(p[3])
    terms.append((s, *rows))


def quartic(P):
    total = 0
    grad = dict.fromkeys(triples, 0)
    for s, i, j, k, l in terms:
        total += s*P[i]*P[j]*P[k]*P[l]
        grad[i] += s*P[j]*P[k]*P[l]
        grad[j] += s*P[i]*P[k]*P[l]
        grad[k] += s*P[i]*P[j]*P[l]
        grad[l] += s*P[i]*P[j]*P[k]
    return total, grad


def numerator(data, Q):
    # Three times the derivative, to avoid symmetrization denominators.
    D, grad = data
    return tuple(sum((grad[t, i, j]+grad[i, t, j]+grad[i, j, t])*Q[i, j]
                     for i, j in pairs) for t in I)


def random_symmetric(indices):
    a = {}
    for t in indices:
        a[t] = a.setdefault(tuple(sorted(t)), R.randrange(-5, 6))
    return a


def draw(P):
    data = quartic(P)
    D = data[0]
    assert D
    Q = random_symmetric(pairs)
    for v in [tuple(int(i == j) for i in I) for j in I]+[(4, -5, 7)]:
        Q1 = {(i, j): Q[i, j]+3*sum(v[r]*P[r, i, j] for r in I)
              for i, j in pairs}
        assert numerator(data, Q1) == tuple(x+12*D*y for x, y in zip(numerator(data, Q), v))


for i in range(24):
    draw(random_symmetric(triples))
print('general cubic translations', 24*4)

for a, b, c in [(1, 3, 2), (-2, 2, 5), (1, 0, 1), (4, -3, 0)]:
    A = [[a, b], [b, c]]
    P = {t: A[sorted(t)[0]][sorted(t)[1]] if t.count(2) == 1 else 0 for t in triples}
    draw(P)
    data = quartic(P)
    assert data[0] == 24*(a*c-b*b)**2
    Q = {(i, j): (1+min(i, j)) if (i == 2) != (j == 2) else 0 for i, j in pairs}
    assert numerator(data, Q)[2] == 0
    print('binary matrix', a, b, c, 'quartic', data[0], 'new component zero')
