"""Direct ternary compact average on one positive binary source line."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import prod, factorial, comb
from sympy import Matrix, symbols, hessian, Poly

indices = range(3)
perms = list(permutations(indices))


def direct():
    z = symbols('u v w')
    t = symbols('t')
    for rows in (((1,0,0),(0,1,0),(0,0,1)), ((1,1,2),(1,3,1),(2,1,-1))):
        g = Matrix(rows)
        forms = g*Matrix(z)
        assert g.det()
        f = prod(forms)
        for r in indices:
            p = f+t*forms[r]**3/6
            H = hessian(p,z).det()
            A = Poly(H,*z)
            B = Poly(p,*z)
            for i in indices:
                # kappa=2, derivative scalar 2*(2-6)=-8 and alpha!=6.
                q = -6*(A.coeff_monomial(z[i]**3)*B.coeff_monomial(prod(z)) -
                        A.coeff_monomial(prod(z))*B.coeff_monomial(z[i]**3))/8
                q = Poly(q,t)
                expected = g.det()**2*(g.per()*g[r,i]**3 -
                            6*prod(g[r,j] for j in indices)*prod(g[j,i] for j in indices))
                assert q.nth(0)==0 and q.nth(1)==expected
    print('transformed ternary derivatives:',18)


def mon(*factors):
    a = [0]*9
    for i,j in factors:
        a[3*i+j]+=1
    return tuple(a)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def multiply(A,B):
    out = Counter()
    for a, c in A.items():
        for b, v in B.items():
            out[add(a,b)] += c*v
    return {k:v for k,v in out.items() if v}


def average():
    # Input x_1^3 x_2^3 in the auxiliary S^6. Average the location i
    # of the missing letter and multiply by Q_{3i}. Suppress det(g)^2.
    # The output direction is the cube of letter 0, forcing the auxiliary
    # exponents (0,3,3). Column and row indices are zero-based.
    det = {mon(*enumerate(p)):(-1)**sum(i>j for k,i in enumerate(p)
                                         for j in p[k+1:]) for p in perms}
    per = {k:1 for k in det}
    base = Counter()
    for i in indices:
        j,k = [l for l in indices if l!=i]
        first = Counter(multiply(per,{mon(*([(0,i)]*3)):1}))
        second = mon(*([(0,v) for v in indices]+[(u,i) for u in indices]))
        first[second] -= 6
        aux = {}
        for e in range(4):
            a = mon(*([(1,j),(2,k)]*e+[(2,j),(1,k)]*(3-e)))
            aux[a] = comb(3,e)**2
        base.update(multiply(first,aux))
    one = {mon():1}
    D = one
    for _ in range(4):
        D = multiply(D,det)
    test = dict(base)
    expected = {0:0, 2:0, 4:Fraction(4,6125), 6:Fraction(32,121275),
                12:Fraction(1268,13936923)}
    for n in range(13):
        if n in expected:
            # Padded by [xyz]^n. On the split orbit this gives per(g)^n.
            # The compact integral of degree 3m is projection onto det^m.
            m = n+4
            fact = [factorial(i) for i in range(m+1)]
            norm = lambda a:prod(fact[i] for i in a)
            den = sum(c*c*norm(a) for a,c in D.items())
            assert 2*den==factorial(m)*factorial(m+1)*factorial(m+2)
            num = sum(D.get(a,0)*v*norm(a) for a,v in test.items())
            ans = Fraction(num,3*den)
            # This particular unadjusted multiplier loses the first derivative
            # at the first two paddings, both outside the hypotheses of (9).
            assert ans == expected[n]
            print('padding, b, projected derivative coefficient:', n,n+4,ans)
        if n<12:
            test = multiply(test,per)
            D = multiply(D,det)


if __name__ == '__main__':
    direct()
    average()
