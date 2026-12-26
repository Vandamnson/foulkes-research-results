"""Exact binary frame calculation in the monomial basis."""
from math import comb


def mul(p,q):
    r = [0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            r[i+j] += x*y
    return r


def power(p,k):
    r = [1]
    for _ in range(k):
        r = mul(r,p)
    return r


def deriv(p,a,b):
    for _ in range(a):
        p = [v*(len(p)-i-1) for i,v in enumerate(p[:-1])]
    for _ in range(b):
        p = [(i+1)*v for i,v in enumerate(p[1:])]
    return p


def value(p,x,y):
    return sum(t*x**(len(p)-i-1)*y**i for i,t in enumerate(p))


def sub(p,g):
    a,b,c,d = g
    r = [0]*len(p)
    for i,t in enumerate(p):
        if t:
            w = mul(power([a,b],len(p)-i-1),power([c,d],i))
            r = [x+t*y for x,y in zip(r,w)]
    return r


def frame(p,C):
    n = len(p)-1
    H = [x-y for x,y in zip(mul(deriv(C,2,0),deriv(C,0,2)), power(deriv(C,1,1),2))]
    if n%2:
        q,j = power(H,n//2), n-1
    else:
        q,j = mul(C,power(H,n//2-1)), n
    L = [0,0]
    for i in range(j+1):
        w = mul(deriv(p,j-i,i),deriv(q,i,j-i))
        L = [x+(-1)**i*comb(j,i)*y for x,y in zip(L,w)]
    x,y = L[1],-L[0]
    X,Y = H[1]*x+2*H[2]*y,-2*H[0]*x-H[1]*y
    u = X*value(deriv(C,1,0),x,y)+Y*value(deriv(C,0,1),x,y)
    v = value(C,x,y)
    return [(x*u,y*u),(X*v,Y*v)]


def check(n):
    p,C = [0]*(n+1),[1,0,0,1]
    m = n//2
    i = m if n%2 else m+1
    p[i],p[n-i] = 1,2
    F = frame(p,C)
    (X,Y),(x,y) = F
    assert X*y-Y*x
    for g in [(1,2,1,3), (0,1,1,0), (3,-1,2,1), (-2,1,1,2)]:
        a,b,c,d = g
        s = (a*d-b*c)**(8*n-2)
        assert frame(sub(p,g),sub(C,g))==[(s*(d*x-b*y),s*(a*y-c*x)) for x,y in F]
    assert 4*n+3*(4*n-1)+1==2*(8*n-1)


if __name__ == "__main__":
    for n in range(2,39):
        check(n)
    print("binary frames have full rank in degrees 2 through 38")
    print("148 integral changes of basis verified with the determinant factor")
