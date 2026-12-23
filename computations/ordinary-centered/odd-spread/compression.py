"""Test the compression identity with independent ground and wedge formulas."""
from math import comb, factorial
from sympy import Matrix, symbols, Poly, expand
from functools import cache

t,x,y = symbols('t x y')


@cache
def entry(n,i,j):
    # Monomial coefficient for exp(E) exp(t F) on Sym^n.
    image = ((1+t)*x+t*y)**(n-j)*(x+y)**j
    return Poly(image,x,y).coeff_monomial(x**(n-i)*y**i)


def split(coeff):
    # On weight zero of spin j the diagonal coefficient is
    # sum_i binom(j,i)*binom(j+i,i)*t^i. Back-substitute by degree.
    pieces = {}
    degree = max(Poly(z,t).degree() for z in coeff)
    for j in range(degree,-1,-1):
        leading = coeff.applyfunc(lambda z: Poly(z,t).nth(j))/comb(2*j,j)
        basis = sum(comb(j,i)*comb(j+i,i)*t**i for i in range(j+1))
        pieces[j]=leading
        coeff = (coeff-basis*leading).applyfunc(expand)
    assert coeff==Matrix.zeros(coeff.rows)
    return pieces


def test(r,s,pad,n):
    # Evaluation of det(P)^r (det(Q)/4)^s R^pad at F.g on ground.
    a,b,c = [entry(2,1,i) for i in range(3)]
    first = b*b-a*c
    second = (4*b*b-a*c)/4
    assert first==1 or expand(first)==1
    top = expand(first**r*second**s*b**pad)
    # Direct coefficient of the normalized tensor in its own orbit
    # in the larger space before multiplying the ground polynomials.
    def wedge(deg,lo):
        return Matrix([[entry(deg,i,j) for j in (lo,lo+1)]
                       for i in (lo,lo+1)]).det()
    bottom = expand(wedge(1,0)**r*wedge(3,1)**s*entry(2,1,1)**pad)
    assert top==bottom

    # Balanced subspace of S^n tensor S^n. Use all input columns.
    gram = Matrix.diag(*[(factorial(i)*factorial(n-i))**2 for i in range(n+1)])
    mixed = Matrix([[entry(n,i,j)*entry(n,n-i,n-j)
                     for j in range(n+1)] for i in range(n+1)])
    left = split((top*mixed).applyfunc(expand))
    right = split((bottom*gram*mixed).applyfunc(expand))
    total = Matrix.zeros(n+1)
    for j in sorted(left):
        assert gram*left[j]==right[j]
        assert right[j].is_positive_semidefinite
        total += right[j]
    assert total==gram
    # A cutoff strictly smaller than the top width already works.
    cutoff = max(left)-1
    trimmed = total-right[max(left)]
    assert trimmed.is_positive_definite and trimmed!=total
    print('r s pad n, spin cutoff, ranks before/after, nonzero removed:',
          r,s,pad,n,cutoff,gram.rank(),trimmed.rank(),right[max(left)].rank())


if __name__=='__main__':
    for r,s,pad,n in ((1,1,1,1),(2,2,7,2),(2,3,4,3),(1,3,5,4)):
        test(r,s,pad,n)
