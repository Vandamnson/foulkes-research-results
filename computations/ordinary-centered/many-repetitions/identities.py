"""Exact coefficients of the ternary pairs used in the proof."""
from itertools import product
from fractions import Fraction as Q
from random import Random
from math import prod

assert __debug__


def two(cols, edges, marks):
    assert len(edges) == len(marks)
    out = 0
    for choices in product(range(3), repeat=len(edges)):
        if {e[i] for e,i in zip(edges,choices)} != set(marks):
            continue
        out += prod(cols[e[(i+1)%3]]-cols[e[(i+2)%3]]
                    for e,i in zip(edges,choices))
    return out


def run():
    n = 0
    rng = Random(177)
    for _ in range(500):
        t = [rng.randrange(-100,101) for _ in range(4)]
        i,j,a,b = range(4)

        def br(x,y):
            return t[x]-t[y]

        u = br(i,a)*br(j,b)
        v = br(i,b)*br(j,a)
        assert u-v == br(i,j)*br(a,b)
        x = -two(t,[(i,j,a),(i,j,b)], {i,j})
        y = -two(t,[(i,a,j),(i,a,b)], {i,a})
        assert x == u+v and y == u-2*v
        assert Q(2*x+y,3) == u
        assert Q(x-y,3) == v
        assert two(t,[(i,j,a)]*2,{i,j}) == -2*br(i,a)*br(j,a)
        w = -two(t,[(i,a,b),(j,a,b)],{a,b})
        assert w == u+v
        assert 2*u-w == br(i,j)*br(a,b)
        n += 1
    print("four-label calculations",n)


def cap():
    tests = 0
    for s in range(3,22):
        p = max(8,s+s%2)
        # Four endpoint moves from parallel edges, all destinations allowed.
        for a,b,c,d in product(range(2,s),repeat=4):
            sizes = [p-2,p-2]+[0]*(s-2)
            for j in (a,b,c,d):
                sizes[j] += 1
            assert sum(sizes) == 2*p and max(sizes)<=p-2
            tests += 1
    print("cap checks",tests)


def petal():
    from itertools import permutations
    rng = Random(24312)
    for _ in range(1000):
        v = [rng.randrange(-20,21) for i in range(8)]
        c,d,x,y,s,t,a,b = range(8)

        def e(i,j):
            return v[i]-v[j]

        def tri(i,j,k):
            return e(i,j)*e(j,k)*e(k,i)

        assert 2*e(c,x)*e(d,x)*e(c,y)*e(d,y) == (
            e(c,x)**2*e(d,y)**2 + e(d,x)**2*e(c,y)**2 - e(c,d)**2*e(x,y)**2)
        assert 2*e(c,x)*e(c,y)*e(x,s)*e(y,t) == (
            e(c,x)**2*e(y,s)*e(y,t) + e(c,y)**2*e(x,s)*e(x,t)
            -e(x,y)**2*e(c,s)*e(c,t) + e(c,x)*e(c,y)*e(x,y)*e(s,t))
        val = 0
        for p in permutations(range(3)):
            sgn = prod(1 if p[i]<p[j] else -1 for i in range(3) for j in range(i+1,3))
            val += sgn*prod(e(j,(c,a,b)[p[i]])**2 for i,j in enumerate((c,x,y)))
        assert val == 2*tri(c,x,y)*tri(c,a,b)
    print("three identities on 1000 inputs")


if __name__ == "__main__":
    run()
    cap()
    petal()
