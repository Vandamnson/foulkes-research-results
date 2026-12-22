"""Check the decomposition by Weyl characters, and (11) by interpolation."""
from itertools import permutations
from math import comb, factorial,prod
from functools import cache
assert __debug__

def parity(r):
    return (-1)**sum(x>y for i,x in enumerate(r) for y in r[i+1:])

def det(Y):
    return sum(parity(p)*prod(Y[i][j] for i,j in enumerate(p))
               for p in permutations(range(len(Y))))

@cache
def schur(shape,alphabet):
    n=len(alphabet)
    shape=shape+(0,)*(n-len(shape))
    V=prod(x-y for i,x in enumerate(alphabet) for y in alphabet[i+1:])
    A=det([[x**(shape[j]+n-j-1) for j in range(n)] for x in alphabet])
    assert A%V==0
    return A//V

def minors(x,y):
    return tuple(x[0]*y[j]-x[j]*y[0] for j in (1,2))

@cache
def factors(U):
    x,y,w,z=U
    p,P=minors(x,y)
    q,Q=minors(w,z)
    return p,q,p*Q-P*q,det(U)

def high(U,d,r,s):
    p,q,B,C=factors(U)
    return p**(d-r)*q**(d-r-1)*B**(r-s)*C**s

def shear(U,i,j,t):
    W=list(U)
    W[i]=tuple(x+t*y for x,y in zip(U[i],U[j]))
    return tuple(W)

def derivative(f,d):
    # Derivative at zero by successive forward differences, degree <=d.
    row=[f(t) for t in range(d+1)]
    scale=factorial(d)
    a=0
    for i in range(1,d+1):
        row=[y-x for x,y in zip(row,row[1:])]
        a+=(-1)**(i-1)*row[0]*(scale//i)
    assert a%scale==0
    return a//scale

def check():
    W=((1,0,0,0),(0,1,0,0),(1,1,0,1),(0,1,1,0))
    Z=((3,4,-1,0),(2,1,2,-1),(0,2,1,3),(1,-2,0,1))
    assert factors(W)==(1,1,1,-1)
    assert all(factors(Z))
    words=[tuple(tuple(x[i]+(3*x[j] if i==j+1 else 0)
                       for i in range(4)) for x in Z) for j in range(3)]
    n=m=0
    for d in range(2,33):
        shapes=[]
        for r in range(d):
            for s in range(r+1):
                shapes.append((2*d-1-s,2*d-1-r,r,s))
                for A in words:
                    assert high(A,d,r,s)==high(Z,d,r,s)
                left=derivative(lambda t:high(shear(W,1,2,t),d,r,s),d)
                def other(t):
                    V=shear(W,3,0,t)
                    return high(V[2:]+V[:2],d,r,s)
                right=derivative(other,d)
                expect=2*d-r-s if (r-s)%2==0 else r-s
                assert (left-right)*(-1)**s==expect>0
                n+=1
        assert len(set(shapes))==comb(d+1,2)
        for alphabet in [(1,3,4,7),(1,2,5,7,11)]:
            assert schur((d,d),alphabet)*schur((d-1,d-1),alphabet)==sum(
                schur(sh,alphabet) for sh in shapes)
            m+=1
    print('degrees 2 through 32, determinant character equalities',m)
    print('highest polynomials',n,'raising substitutions',3*n,
          'independent directional differences',2*n)

if __name__=='__main__':
    check()
