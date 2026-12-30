"""Tests for the exchanges on the leading coefficients in Square.md."""
from fractions import Fraction as F
from math import comb, prod
from random import Random


def det(A):
    m = [list(v) for v in A]
    p = 1
    for j in range(len(m)):
        i = next((i for i in range(j,len(m)) if m[i][j]), None)
        if i is None:
            return 0
        if i!=j:
            p = -p
            m[j],m[i] = m[i],m[j]
        pivot = m[j][j]
        p *= pivot
        for i in range(j+1,len(m)):
            c = F(m[i][j],pivot)
            m[i] = [x-c*y for x,y in zip(m[i],m[j])]
    return p


def test(d,h):
    rng=Random(3782+31*d+h)
    def vec():
        return tuple(rng.randint(-9,9) for _ in range(d+1))
    def base(C):
        return det([u[:d] for u in C])

    for _ in range(12):
        U = [vec() for _ in range(d)]
        while not base(U):
            U = [vec() for _ in range(d)]
        B = base(U)
        X,Y,R = vec(),vec(),vec()
        def g(W):
            return F(det(U+[W]),B)
        for i in range(d):
            def replace(W):
                return U[:i]+[W]+U[i+1:]
            def a(W):
                return F(base(replace(W)),B)
            # A directional derivative replaces a single column
            # in one determinant factor. The products have h factors.
            def D(W,*args):
                def factor(P,V):
                    return base(P) if V is None else det(P+[V])
                b2 = base(replace(W))
                pairs = [(B,b2)]*(h-len(args))
                pairs += [(factor(U,V),factor(replace(W),V)) for V in args]
                z,dz = 1,0
                for x,dx in pairs:
                    z,dz = z*x,dz*x+z*dx
                assert z == B**(h-len(args))*prod(det(U+[V]) for V in args)
                return dz
            one = B**h*a(X)*g(R)
            two = B**h*(a(X)*g(Y)+a(Y)*g(X))*g(R)
            assert (h*h-1)*one==h*D(X,R)+D(R,X)
            assert (h+1)*(h-2)*two==h*(D(X,R,Y)+D(Y,R,X))+2*D(R,X,Y)
            # Substitute the distinguished argument as a repeated
            # column, then replace one copy.
            assert D(X,U[i])==-B**h*g(X)
            assert D(X,U[i],Y)==-B**h*g(X)*g(Y)
    print('dimension',d,'exponent',h,'tested replacements',12*d)


for d in range(1,7):
    test(d,4*d+4)
for d in range(1,81):
    for h in range(4*d+4,4*d+94,2):
        assert F(4*d*h,(h+1)*(h-2))<2
        assert F(2*d*h,h*h-1)<2
for n in range(4,24):
    for j in range(250):
        assert F(j+1,comb(n+j-1,j))<=1
        if j%2:
            assert F((j+1)*(j+2),comb(n+j-1,j))<2
print('terminal inequalities and compression samples passed')
