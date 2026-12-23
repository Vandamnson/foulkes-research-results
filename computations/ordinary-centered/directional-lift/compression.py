"""Exact SL(2) compressed projectors for mixed collections of labelled sites."""
from functools import cache
from itertools import product
from math import comb, factorial, prod
from sympy import Matrix, Poly, Rational, symbols

T = symbols('T')
one = Poly(1, T)
zero = Poly(0, T)


@cache
def entry(n, i, j):
    # The coefficient of monomial i in exp(E)exp(T F) on monomial j.
    # Column letters are (1+T)x+Ty and x+y respectively.
    return sum((comb(n-j, z)*comb(j, i-z)*Poly(T, T)**z *
                Poly(1+T, T)**(n-j-z)
                for z in range(max(0, i-j), min(i, n-j)+1)), zero)


@cache
def triple(i, j):
    # The active submatrix on x^2 y and x y^2.
    return entry(3, i+1, j+1)


@cache
def factor(p, t, i, j):
    if t <= 2:
        n = p + 2*t
        # Psi row i has entry 2^t binom(p,i)/binom(n,i+t).
        # Its adjoint on every column has the same positive scalar.
        a = Rational(comb(p, i), comb(n, i+t))
        adjoint = a * factorial(i)*factorial(p-i) / (factorial(i+t)*factorial(n-i-t))
        assert adjoint == Rational(factorial(p), factorial(n))
        return entry(n, i+t, j+t)*a
    # For independent directions Psi is multiplication after p
    # separate maps. Its adjoint is symmetric inclusion up to scale.
    # Calculate the symmetric power of the compressed 2 by 2 matrix.
    ans = zero
    for z in range(max(0, i-j), min(i, p-j)+1):
        ans += (comb(p-j, z)*comb(j, i-z)*triple(0, 0)**(p-j-z) *
                triple(1, 0)**z*triple(0, 1)**(j-i+z)*triple(1, 1)**(i-z))
    # Compare to distributing the input and summing over all ordered outputs.
    independent = zero
    for out in product(range(2), repeat=p):
        if sum(out) == i:
            independent += prod((triple(b, int(l >= p-j)) for l, b in enumerate(out)),
                                start=one)
    assert independent == ans
    return ans


def test(sites):
    # Scalars common to the whole list have been dropped.
    k = len(sites)
    h, v = map(sum, zip(*sites))
    e = 2+h-v
    p = tuple(2+t-s for s, t in sites)
    assert e >= 0 and e+sum(p) == 2*(k+1)
    pad = 3*(h+v)-k-2*h-sum(t if t <= 2 else n
                             for (_, t), n in zip(sites, p))
    assert pad >= 0
    # The d=2 determinant factor is trivial on SL(2).
    fixed = entry(4, 2, 2)**h*entry(2, 1, 1)**pad
    degrees = p+(e,)
    labels = [a for a in product(*(range(n+1) for n in degrees))
              if sum(a) == k+1]

    def coefficient(a, b):
        g = prod(factorial(i)*factorial(n-i) for i, n in zip(a, degrees))
        val = fixed*entry(e, a[-1], b[-1])*g
        for l, (_, t) in enumerate(sites):
            val *= factor(p[l], t, a[l], b[l])
        return val

    # Recover the projected Gram forms by SL(2) spin.
    mat = [[coefficient(a, b) for b in labels] for a in labels]
    n = len(labels)
    high = max(v.degree() for row in mat for v in row)
    raw = [Matrix(n, n, lambda i, j: mat[i][j].nth(l)) for l in range(high+1)]
    whole = raw[0]
    assert whole.is_diagonal() and whole.is_positive_definite
    pieces = {}
    for j in range(high, -1, -1):
        pieces[j] = raw[j]/comb(2*j, j)
        assert pieces[j].is_symmetric() and pieces[j].is_positive_semidefinite
        for i in range(j+1):
            raw[i] = raw[i] - pieces[j]*(comb(j, i)*comb(j+i, i))
    assert all(a.is_zero_matrix for a in raw)
    kept = Matrix.zeros(n)
    least = None
    for j in range(high+1):
        kept += pieces[j]
        if least is None and kept.is_positive_definite:
            least = j
    assert kept == whole and least < high and pieces[high].rank() > 0
    # Check the actual signed compact average with the shortest admissible
    # padding N for this parity. In SU(2), z=F(g.xy) is uniform in [-1,1],
    # T=(z-1)/2 for diagonal entries on weight zero. Average T^r explicitly.
    m = max(2, 2*((h+1)//2))
    m0 = 3*(h+v)+m+1
    N = 2 + m0%2
    assert N<high and (m0+N)%2==0
    permutation = Matrix.zeros(n)
    for i, a in enumerate(labels):
        permutation[labels.index(tuple(l-j for l,j in zip(degrees,a))),i] = 1
    sym = Matrix.eye(n)+permutation
    assert sym.rank()>0
    cutoff = sum((pieces[j] for j in range(N+1)),Matrix.zeros(n))
    assert cutoff.is_positive_definite
    for j in range(high+1):
        if (j+m0)%2:
            assert (pieces[j]*sym).is_zero_matrix
    # Degree N ground multiplier on the orbit. Homogenize each monomial
    # z^i with J^((N-i)/2), using J(F.g)=1.
    multiplier = [sum((2*j+1)*comb(j,i)*comb(j+i,i)
                      for j in range(N%2,N+1,2) if i<=j)
                  for i in range(N+1)]
    Z = symbols('Z')
    q = Poly(sum(c*((Z-1)/2)**i for i,c in enumerate(multiplier)), Z)
    assert all(i%2==N%2 for (i,), c in q.terms())
    # Integrate the untrimmed matrix polynomial against the multiplier.
    integral = Matrix.zeros(n)
    for i in range(high+1):
        moment = sum(c*Rational((-1)**(i+l), i+l+1)
                     for l,c in enumerate(multiplier))
        integral += moment*Matrix(n,n,lambda r,s: mat[r][s].nth(i))
    assert integral*sym==cutoff*sym and (integral*sym).rank()==sym.rank()
    print('sites, dimension, first full rank, top spin, top rank, padding,',
          'recovered symmetric rank:', sites, n, least, high,
          pieces[high].rank(), N, sym.rank())


if __name__ == '__main__':
    for sites in [((2, 1),), ((1, 2),), ((1, 3),), ((3, 3),),
                  ((2, 1), (1, 3)), ((2, 2), (3, 4)), ((3, 2), (2, 4))]:
        test(sites)
