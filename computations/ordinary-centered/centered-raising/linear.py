"""Exact constants and elementary matching identities for the linear range."""
from fractions import Fraction as F
from math import comb, factorial
from four import pair, C

def constants():
    for k,den,r,e,c,lhs,rhs in [(4,48,283,76,304,628,567),(8,40,321,83,344,724,591)]:
        R,E,C0,L,H=[F(w,1000) for w in [r,e,c,lhs,rhs]]
        K=F(1,den)
        assert R>=3*K and (R-3*K)**2>=4*K*(F(1,2)+R**2)
        assert E**2 >= F(3,5)**2*F(76,100)*K
        assert C0**2>=R**2+K*(F(1,2)+R**2)
        assert C0/R < F(112,100)
        W=F(475,1000)-E
        z=(R-E)/W
        assert 0<z<1 and 0<C0/W<1
        a=2*W*(1-z**k*(k+1-k*z))
        b=F(168,100)*(C0/W)**k
        assert a>L>H>b
        print('first k',k,'scaled lower',a,'scaled cost',b)


def match(a,b,i):
    return 0 if i<0 else comb(a,i)*comb(b,i)*factorial(i)


def identities():
    ntests=0
    for a in range(1,37):
        for b in range(a,a+30):
            for i in range(a+2):
                v=match(a-1,b-1,i)+(a+b-1)*match(a-1,b-1,i-1)
                if a>=2:
                    v-=(a-1)*(b-1)*match(a-2,b-2,i-2)
                assert v==match(a,b,i)
                ntests+=1
    print('determinant coefficients',ntests)
    count=0
    tests=0
    for k in range(4,22,2):
        for n in (40*k,40*k+1):
            s=n//2
            for r in range(k):
                for e in range(k):
                    for N in (1,2,4):
                        m=n*N+r+e
                        assert pair(k,n,s,N,r,e)>0
                        count+=1
                        for j in (r, r+n, m-e):
                            v=sum((-1)**i*match(m-j,s,k-i)*match(j,n-s,i)
                                  for i in range(k+1))
                            assert v*factorial(k)==C(n,s,m,j,k)
                            p=(m-j)*s
                            u=j*(n-s)
                            zz=F(p*(m-j+s-1)+u*(j+n-s-1),(m*n)**2)
                            q=F(s,n)-F(j,m)
                            assert n*zz<=q*q+F(1,2)<=F(76,100)
                            tests+=1
    print('positive weighted sums',count)
    print('matching coefficients and second moment bounds',tests)


if __name__=='__main__':
    constants()
    identities()
