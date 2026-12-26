"""Test polynomial frame covariance after clearing by the determinant."""
from itertools import product, permutations
from math import prod


def det(A):
    return sum((-1)**sum(i>j for m,i in enumerate(p) for j in p[m+1:])*
               prod(A[i][j] for i,j in enumerate(p)) for p in permutations(range(len(A))))


def adj(A):
    return [[(-1)**(i+j)*det([v[:i]+v[i+1:] for v in A[:j]+A[j+1:]])
             for j in range(len(A))] for i in range(len(A))]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def apply(A,b):
    return [dot(r,b) for r in A]


def frame(A):
    # Compose the diagonal example with A. Each Q inverse is replaced
    # by an adjugate, incorporating every determinant in the formula.
    f = len(A)
    I = range(f)
    At = list(zip(*A))
    Q = [[dot(x,y) for x in At] for y in At]
    C = {(i,j,k):sum((m+1)*r[i]*r[j]*r[k] for m,r in enumerate(A))
         for i,j,k in product(I,repeat=3)}
    B = adj(Q)
    v = [sum(C[i,j,k]*B[j][k] for j,k in product(I,repeat=2)) for i in I]
    r = apply(B,v)
    s = dot(v,r)
    D = [[sum(C[i,j,k]*r[k] for k in I) for j in I] for i in I]
    out = []
    for i in I:
        out.append([s**(f-i-1)*x for x in r])
        r = apply(B,apply(D,r))
    return out


def test(f):
    I = range(f)
    identity = [[int(i==j) for j in I] for i in I]
    F = frame(identity)
    assert det(F)
    h = 3*f-1
    assert 2*(f-1)*h+3*(2*f-1)+1==2*h*f
    for m in range(1,6):
        A = [[int(i==j)*(m+2)+int((j+1)%f==i)*m for j in I] for i in I]
        if m%2:
            A.reverse()
        assert det(A)
        assert [apply(A,b) for b in frame(A)]==[[det(A)**(2*h)*x for x in b] for b in F]


if __name__ == "__main__":
    for f in range(2,7):
        test(f)
    print("quadratic and cubic frames tested in dimensions 2 through 6")
    print("25 determinant covariance identities verified")
