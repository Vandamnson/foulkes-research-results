"""Exact tests for the wedge estimate, generalized Cramer rule and projection."""
from collections import defaultdict
from itertools import combinations_with_replacement
from math import factorial, prod, comb
from random import Random
from sympy import Rational as Q, Matrix, eye, zeros


def fock(d, sign):
    # Observe a coordinate in the rational unit direction z.
    z = eye(d)[:,0] - Q(2,d)*Matrix([1]*d)
    assert z.dot(z) == 1
    t = Q(7,5)
    action = eye(d)+(t-1)*z*z.T
    labels = [tuple(1+sign*(i==j) for j in range(d)) for i in range(d)]
    gram = zeros(d,d)
    for j, a in enumerate(labels):
        # All original monomials have the same norm. Multiply the
        # transformed linear forms and read coefficients on our list.
        poly = {(0,)*d: 1}
        for k, count in enumerate(a):
            for _ in range(count):
                nxt = defaultdict(int)
                for b, c in poly.items():
                    for i in range(d):
                        if b[i] < 1+(sign==1):
                            exp = list(b)
                            exp[i] += 1
                            nxt[tuple(exp)] += c*action[i,k]
                poly = nxt
        for i, b in enumerate(labels):
            gram[i,j] = poly.get(b,0)
        moments = {0: 1}
        for i, count in enumerate(a):
            new = defaultdict(int)
            for u, coeff in moments.items():
                for v in range(count+1):
                    new[u+v] += coeff*z[i]**(2*v)*Q(comb(count,v), factorial(v))
            moments = new
        moments = [moments[k]*factorial(k) for k in range(sum(a)+1)]
        assert all(x <= 2**k for k,x in enumerate(moments))
        assert sum(x*(t-1)**k for k,x in enumerate(moments)) == gram[j,j] <= 5
    assert gram.T == gram
    det = gram.det()
    assert 0 < det <= prod(gram.diagonal()) <= 5**d
    return det


def cramer(d, rng):
    N = d+3
    def rand(rows, cols):
        return Matrix(rows, cols, lambda i,j:rng.randrange(-7,8))
    # Nondecomposable test: the last two basis vectors of a wedge
    # are replaced by a sum of disjoint pairs.
    def D(T):
        return sum(T[:,list(range(d-2))+[a,a+1]].det()
                   for a in (d-2,d))
    L, b, c = rand(d,N), rand(1,N), rand(1,d)
    while not D(L):
        L = rand(d,N)
    def numer(T):
        out = []
        for i in range(d):
            B = L.copy()
            B[i,:] = T
            out.append(D(B))
        return Matrix([out])
    assert numer(b+c*L) == numer(b)+D(L)*c
    assert numer(b-numer(b)*L/D(L)) == zeros(1,d)


def exact_projection(c,n):
    # SU(2) matrices (x,y,-conj(y),conj(x)). In degree 2(c-n),
    # the width <= c summands are spanned by det^(c-2n) times
    # degree 2n monomials in four entries when c >= 2n.
    def exps(k, dim):
        for x in combinations_with_replacement(range(dim), k):
            yield tuple(x.count(i) for i in range(dim))
    def expand(mult):
        out = {(0,0,0,0): 1}
        for terms in mult:
            v = defaultdict(int)
            for mon, coeff in out.items():
                for i,j,r in terms:
                    a = list(mon)
                    a[i] += 1
                    a[j] += 1
                    v[tuple(a)] += r*coeff
            out = v
        return out
    def haar(a,b,c,d):
        return 0 if a!=d or b!=c else Q(
            (-1)**b*factorial(a)*factorial(b),factorial(a+b+1))
    def character(a,b,c,d):
        return Q(int(b==c==0 and a==d)
                 +(-1)**(n+c)*int(a==d==0 and b==c),2)
    ground = [[(0,2,2)],[(0,3,1),(1,2,1)],[(1,3,2)]]
    tests = [expand([ground[i] for i in t])
             for t in combinations_with_replacement(range(3),n)]
    # The determinant is identically 1 on both subgroups.
    def system(deg):
        M, y = [], []
        for f in exps(deg,4):
            M.append([sum(coeff*haar(*(a+b for a,b in zip(mon,f)))
                          for mon,coeff in q.items()) for q in tests])
            y.append(character(*f))
        M = Matrix(M)
        return M.rows,M.rank(),M.row_join(Matrix(y)).rank()
    low,full = system(2*n),system(2*(c-n))
    assert low[1]==low[2] and full[1]<full[2]
    print('SU(2) c n, low/full (rows,rank,augmented):', c,n,low,full)


if __name__ == '__main__':
    assert Q(7,5)**18 > 5*3*19
    rng = Random(12345)
    for d in range(2,8):
        values = [fock(d,s) for s in (-1,1)]
        print('d, wedge moments (rounded):', d, *(f'{float(x):.6f}' for x in values))
        for _ in range(3):
            cramer(d,rng)
    print('18 nondecomposable translations passed')
    for c,n in [(6,2),(8,2),(10,4)]:
        exact_projection(c,n)
