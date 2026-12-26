"""Quaternary cubic invariants on two rows and the positive family."""
from collections import Counter
from itertools import combinations_with_replacement, permutations


def sign(pi):
    return (-1)**sum(i > j for k, i in enumerate(pi) for j in pi[k+1:])


def sym(d, p, n):
    out = [Counter() for _ in range(n+1)]
    out[0][(0,)*d] = 1
    for mon in combinations_with_replacement(range(d), p):
        u = tuple(mon.count(i) for i in range(d))
        for j in range(1, n+1):
            for v, c in out[j-1].items():
                out[j][tuple(x+y for x, y in zip(u, v))] += c
    return out


def mult(d, p, width):
    assert (2*p*width)%d == 0
    mu = 2*p*width//d
    A = sym(d, p, width+1)
    def entry(k, l, w):
        return sum(c*A[l][tuple(x-y for x, y in zip(w, v))]
                   for v, c in A[k].items())
    # Jacobi-Trudi at (width,width), then Weyl alternation.
    total = 0
    for pi in permutations(range(d)):
        w = tuple(mu-i+pi[i] for i in range(d))
        total += sign(pi)*(entry(width, width, w)-entry(width-1, width+1, w))
    return total


def shape(q):
    z = 3*q
    a, b, c = 6*q-22, 6*q-21, 6*q-19
    h = 3*q-16
    lam = (c+2,)*h+(c,)*(a-4-h)+(z, z, 0, 0)
    assert sum(lam) == a*b and a == len(lam) and c%2
    assert lam == tuple(sorted(lam, reverse=True))
    assert 2*h+10 == a and h == q+2*(q-8)
    assert z+3*(q-8)+5 == c
    assert sum(max(0, c+1-i) for i in lam[:-4]) == 3*q-10
    assert 2*z == a+22


if __name__ == "__main__":
    assert mult(2, 3, 1) == 1
    for w in (2, 4, 6):
        v = mult(4, 3, w)
        print("quaternary cubic plane width", w, "invariant multiplicity", v)
    assert mult(4, 3, 4) > 0
    for i in range(250):
        shape(8+2*i)
    print("binary alternating pairing and positive family sizes", 250)
