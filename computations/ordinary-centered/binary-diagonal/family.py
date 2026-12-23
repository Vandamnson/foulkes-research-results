"""Boundary data and the determinant construction of Section 8."""
from itertools import combinations, permutations
from math import prod
assert __debug__


def large(n):
    a = 2**n
    b,m = a+1,2+a//n**9
    L = b-m
    c,t = 2*n**8,a//n
    q,r = c+10,(L-2)//2
    B,p = q+a*t,(L-2)*c+8*r+2
    A = a*b-B-p
    assert A>=B>q+a*m
    assert 1000*q<a and 1000*m<a and 128*t<=a and t>m
    assert 100*L>99*a and 100*B<a*a and 1000*p<a*a
    assert 2*(B+p)+(q+m)**2<=(L-3)**2
    assert b-q-2*t>=0 and 3<=r+2<=L<=a
    assert 8*r>a and m*m>a and a>n**18
    # First-row contributions of the determinant factors in the product.
    first = c*(a-L+1)+8*(a-r-1)+2*(a-2)+a*t+a*(b-q-2*t)
    assert first==A
    assert n>=128 and 2*n**18>(n+1)**18
    return B.bit_length(),p.bit_length(),m.bit_length()


def minor(M,I):
    return sum((-1)**sum(i>j for k,i in enumerate(order) for j in order[k+1:])
               *prod(M[k][d] for k,d in enumerate(order)) for order in permutations(I))


def matchings(I):
    if not I:
        yield ()
        return
    for j in I[1:]:
        for rest in matchings(tuple(t for t in I[1:] if t!=j)):
            yield ((I[0],j),)+rest


def values(M):
    a = len(M)
    slots = tuple(range(a))
    def H(j):
        return sum(minor(M,I)**2*prod(M[0][i]**2 for i in slots if i not in I)
                   for I in combinations(slots,j))
    F = sum(prod(minor(M,I)**2 for I in matching) for matching in matchings(slots))
    return [H(j) for j in range(2,a+1)]+[F]


def small(a):
    # Exact Vandermonde columns with a nonuniform scaling.
    M = [[(j+2)**(i+1) for j in range(a)] for i in range(a)]
    c = values(M)
    assert min(c)>0
    assert values([row[1:]+row[:1] for row in M])==c
    for j in range(a):
        X = [row[:] for row in M]
        for row in X:
            row[j] *= 3
        assert values(X)==[9*y for y in c]
    weights = [(2*(a-j+1),)+(2,)*(j-1)+(0,)*(a-j) for j in range(2,a+1)]
    weights.append((a,a)+(0,)*(a-2))
    for i in range(a):
        X = [row[:] for row in M]
        X[i] = [2*y for y in M[i]]
        assert values(X)==[y*2**w[i] for y,w in zip(c,weights)]
        for j in range(i):
            X[i] = [u-3*v for u,v in zip(M[i],M[j])]
            assert values(X)==c
    print("slots",a,"highest factors",len(c),"matchings",len(list(matchings(tuple(range(a))))))


if __name__=="__main__":
    print("n and bit lengths B p m")
    for n in range(128,1025):
        row = large(n)
        if n in (128,192,256,512,1024):
            print(n,*row)
    print("large parameter checks",1024-127)
    for a in [4,6]:
        small(a)
