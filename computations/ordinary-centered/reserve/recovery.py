"""Two exact checks on (7)-(9). No symbolic computation package needed."""
from math import prod, factorial
from itertools import permutations
from functools import cache
from random import Random


def cross(x, y):
    return x[0]*y[1]-x[1]*y[0]


def marked_term(i, j, x):
    # d=1, u=1, shape (3,2) has minors of heights 2,2,1.
    # Sum over the ordered, distinct reserve sites used in the three minors.
    a, b = x[i], x[j]
    D = [cross(a,b)+cross(b,z)+cross(z,a) for z in x]
    A = B = 0
    rest = sorted(set(range(len(x)))-{i,j})
    for s,t,v in permutations(rest,3):
        A += D[s]*D[t]*(b[0]-x[v][0])
        B += D[s]*D[t]*(a[0]-x[v][0])
    return A, B


def symmetrize(x, y):
    # Common scalar normalization omitted. Both the original and the
    # exchanged input have site degree one in u,x minus degree in y.
    f = g = 0
    for i,j in permutations(range(len(x)),2):
        u, v = marked_term(i,j,x)
        f += u*y[i]**2*y[j]**3
        g += v*y[i]**2*y[j]**3
    return f, g


def test_incidence():
    n = 10
    # Positive coordinates 1, i, i^2 give a matrix with every minor nonzero.
    x = [(i,i*i) for i in range(1,n+1)]
    a,b = x[:2]
    scale = (n-2)*(n-3)*(n-4)*cross(a,b)**2
    assert marked_term(0,1,[a,b]+[(0,0)]*(n-2)) == (scale*b[0],scale*a[0])
    rng = Random(129)
    rows = []
    for _ in range(2):
        # Third finite differences are exactly in the kernel.
        y = [0]*n
        for i in range(n-3):
            c = rng.randrange(-5,6)
            for t,z in enumerate([-1,3,-3,1]):
                y[i+t] += z*c
        assert all(sum((i+1)**p*z for i,z in enumerate(y)) == 0 for p in range(3))
        row = symmetrize(x,y)
        assert symmetrize([(u+3,v-11) for u,v in x],y) == row
        rows.append(row)
    print('b=10 d=1 rho=(3,2) delta=(5) evaluations',rows)
    print('determinant after imposing incidence',cross(*rows))
    assert cross(*rows)


@cache
def match_sum(indices):
    # Symmetric rectangular invariant on a set of columns u_i=(1,i).
    if not indices:
        return 1
    i = indices[0]
    return sum((j-i)**2 * match_sum(indices[1:k]+indices[k+1:])
               for k,j in enumerate(indices) if k)


def test_average():
    # d=2, p=4. Compute (8) up to a common positive scale by averaging
    # over the unmarked sites. D_{10} differentiates column 0 along column 1.
    # Pairings containing {0,1} contribute zero after differentiation.
    for n in (8,12):
        rest = tuple(range(2,n))
        A = B = 0
        for i,j in permutations(rest,2):
            Q = match_sum(tuple(k for k in rest if k not in (i,j)))
            A += match_sum((0,1,i,j))*Q
            B += 2*(i*(i-1)*(j-1)**2+j*(j-1)*(i-1)**2)*Q
        print('b=%d d=2 stabilizer sums'%n,A,B)
        assert A > 0 and B > 0
        if n == 8:
            # Check the compressed calculation against a full permutation sum.
            a = b = 0
            for i,j,*v in permutations(rest):
                q = (v[1]-v[0])**2 * (v[3]-v[2])**2
                a += match_sum((0,1,i,j))*q
                b += 2*(i*(i-1)*(j-1)**2+j*(j-1)*(i-1)**2)*q
            assert (a,b) == (8*A,8*B)


if __name__ == '__main__':
    assert __debug__
    test_incidence()
    test_average()
