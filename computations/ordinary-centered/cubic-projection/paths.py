"""Binary path reductions and a quartic on ternary cubics."""
from itertools import product, permutations
from math import prod


def mul(a, b):
    x, y, z, w = a
    u, v, r, s = b
    return x*u+y*r, x*v+y*s, z*u+w*r, z*v+w*s


def tr(a):
    return a[0]+a[3]


def dot(a, b):
    return tr(mul(a, b))


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


I = (1, 0, 0, 1)
traceless = [(a, b, c, -a) for a, b, c in product((-1, 0, 1), repeat=3)]
independent = 0
for A, B, C in product(traceless, repeat=3):
    P = mul(mul(A, B), C)
    q = tr(P)
    assert q == tr(mul(mul(B, C), A)) == -tr(mul(mul(A, C), B))
    for i in range(4):
        assert 2*P[i] == dot(A, B)*C[i]-dot(A, C)*B[i]+dot(B, C)*A[i]+q*I[i]
    G = [[dot(X, Y) for Y in (A, B, C)] for X in (A, B, C)]
    assert det(G) == -2*q*q
    independent += int(q != 0)
print('traceless triples', len(traceless)**3, 'nonzero volume', independent)


def sign(w):
    if len(set(w)) < 3:
        return 0
    return (-1)**sum(x > y for i, x in enumerate(w) for y in w[i+1:])


def contraction(m):
    return prod(sign([m[i][j-int(i < j)] for i in range(4) if i != j])
                for j in range(4))


count = {-1: 0, 0: 0, 1: 0}
for m in product(permutations('123'), repeat=4):
    s = contraction(m)
    count[s] += 1
    if s and m[0] == tuple('123'):
        print(*map(''.join, m), 'sign', s)
assert count == {-1: 0, 0: 1272, 1: 24}
print('quartic sign counts', count)
