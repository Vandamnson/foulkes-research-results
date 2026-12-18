"""Independent finite checks for Gaussian and Haar moment formulas."""
from math import factorial as fact,prod
from fractions import Fraction as Q
from functools import cache
assert __debug__


def det(A):
    a=[list(map(Q,row)) for row in A]
    z=1
    for i,row in enumerate(a):
        # The test matrices used for the Hankel integrals are positive definite.
        u=row[i]
        if not u:
            return Q()
        z*=u
        for r in a[i+1:]:
            if r[i]:
                t=r[i]/u
                for j in range(i,len(row)):
                    r[j]-=t*row[j]
    return z


@cache
def hankel(p,x,y):
    # Integrated squared Vandermonde against the beta weights, divided by p!.
    assert min(x,y)>=0
    return det([[Q(fact(x+i+j)*fact(y),fact(x+i+j+y+1))
                 for j in range(p)] for i in range(p)])


def inverse(L,R,p,t):
    return prod(Q(fact(L-i-t)*fact(R-i),fact(L-i)*fact(R-i-t))
                for i in range(1,p+1))


def jacobi():
    trials=0
    for p in range(1,8):
        for q in range(1,5):
            for L in (p+2*q,p+3*q+1,p+10*q+3):
                for R in (2*L,3*L+5,7*L):
                    x=L-p
                    y=R-L-p
                    h=hankel(p,x,y)
                    t=2*q
                    d=inverse(L,R,p,t)
                    e=inverse(R-L,R,p,t)
                    assert d==hankel(p,x-t,y)/h
                    assert e==hankel(p,x,y-t)/h
                    assert (hankel(p,x-q,y-q)/h)**2<=d*e
                    assert d<=Q(R,L-p-t+1)**(p*t)
                    trials+=1
    print('Jacobi moment tests by beta Hankel determinants:',trials)


def jacobians():
    # The real dimension includes both coordinates of each complex off-diagonal.
    trials=0
    for r in range(1,10):
        basis=[(i,i,0) for i in range(r)]
        basis+=[(i,j,k) for i in range(r) for j in range(i) for k in range(2)]
        assert len(basis)==r*r
        for a,b in ((2,-3),(8,1),(-3,-10),(Q(3,2),Q(-5,2))):
            J=prod(det([[1,a],[1,b]]) for _ in basis)
            assert abs(J)==abs(a-b)**(r*r)
            trials+=1
        # P^1/2 diagonal with positive test entries. The determinant is det(P)^r.
        w=[Q(i+3,i+1) for i in range(r)]
        assert prod(w[i]*w[j] for i,j,k in basis)==prod(z*z for z in w)**r
    print('Paired Hermitian Jacobians:',trials,'and 9 congruences')


if __name__=='__main__':
    jacobi()
    jacobians()

