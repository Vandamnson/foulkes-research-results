from fractions import Fraction as F
from math import comb, prod
import sys
sys.path.insert(0,"../centered-raising")
from four import pair, C, fall


def rise(a,b):
    return prod(range(a,a+b))


def coeff(A,B,d,h):
    if h<0 or h>d:
        return 0
    return F((-1)**h * comb(d,h)*rise(d+A+B-1,h), rise(A,h))


def recur(n,k,s,m):
    A=s-k+1
    B=n-s-k+1
    W=A+B
    a=[F((d+W-1)*(d+A)*(m-d),(2*d+W-1)*(2*d+W)) for d in range(k)]
    u=[F(d*(d+B-1)*(m+d+W-1),(2*d+W-2)*(2*d+W-1)) for d in range(k)]
    for d in range(k):
        for h in range(d+2):
            p=coeff(A,B,d,h)
            l=-h*p - (m-h+1)*coeff(A,B,d,h-1)
            r=a[d]*(coeff(A,B,d+1,h)-p)+u[d]*(coeff(A,B,d-1,h)-p)
            assert l==r,(n,k,s,m,d,h,l,r)
    for j in range(k+1):
        Q=sum(coeff(A,B,k,h)*F(fall(j,h),fall(m,h)) for h in range(k+1))
        assert Q*fall(m,k)*fall(s,k)==C(n,s,m,j,k)
    return a,u


def check_constants():
    assert F(9,11)**2>F(648,1000)
    assert F(88,100)**2-F(504,1000)>F(7,100)**2+F(504,2000)
    assert F(676,1000)**2>F(456,1000)
    assert F(913,1000)**2*(F(913,1000)**2-F(456,1000))>F(736,1000)**4
    assert F(624,1000)**2>F(3888,10000)
    T=F(96,100)
    U=T*T-F(3888,10000)
    C=F(684,1000)
    assert T*T*U>C**4
    val=(6*U/(8*T))**2 * (T*T*U/C**4)**3
    assert val>1
    print("Final k=6 squared margin ratio",val)


def sample():
    count=count2=0
    for k in range(2,24,2):
        for n in (2*k+1,2*k+2,10*k,10*k+1,11*k+3):
            for N in (1,2,3,9,10):
                for off in (0,k-1,2*k-2):
                    m=n*N+off
                    a,u=recur(n,k,n//2,m)
                    count+=1
                    if n<10*k: continue
                    R2=F(36,100)*(1+F(8,10*N))
                    b=F(1,n-2*k+2)
                    for d in range(k):
                        assert abs(1-2*(a[d]+u[d])/m)<=b
                        if d:
                            assert 4*a[d-1]*u[d]/m**2 <R2/4
                    assert 1-F(2*(k-1),n+k-1)-b>=F(9,11)
                    for r in range(k):
                        if off-r in range(k):
                            assert pair(k,n,n//2,N,r,off-r)>0
                            count2+=1
    print("Hahn identities in full coefficients",count)
    print("Positive pairings",count2)


if __name__=="__main__":
    check_constants()
    sample()
