"""Integer checks of the partition recursion, finite constants and rectangular family."""
from math import isqrt, factorial
from fractions import Fraction as F
from spaces import *

def partitions(M):
    p=[1]+[0]*M
    for j in range(1,M+1):
        for i in range(j,M+1):p[i]+=p[i-j]
    return p

def recurrence():
    M=2400
    P=partitions(M)
    sig=[0]*(M+1)
    for k in range(1,M+1):
        for j in range(k,M+1,k):sig[j]+=k
    for v in range(1,M+1):
        assert sum(sig[k]*P[v-k] for k in range(1,v+1))==v*P[v]
    # A stronger rational lower bound for the induction factor than the one needed.
    # The finite tests use perfect square m and (1-1/(10n))^10 <= exp(-1/n).
    assert F(11,10)*(1-6*F(1,100))>1
    assert sum(F(5**i,factorial(i)) for i in range(8))>100
    num=0
    for n in range(10,49):
        m=n*n
        z=F(10*n-1,10*n)**10
        assert sum((i+(i//2 if i%2==0 else 0))*z**i for i in range(1,6*n+1))>m
        step=F(10*n+1,10*n)**10
        x=step**6
        # exp(-6) < 1/300 and step < exp(1/n).
        for u in range(6*n,m+1,7):
            factor=x**(u//6)*step**(u%6)
            for v in (u,(m+u)//2,m):
                assert 300*P[v]>=factor*P[v-u]
                num+=1
    print('Exact partition recurrence identities',M)
    print('Rational exponential comparisons',num)

def constants():
    count=0
    for a in (100,101,125,200,300,1000,10**6,10**8,10**12):
        m=p=J=a*a
        assert 2*(J+1)*(J+2)*((p+1)*(J+1)+(J+1)**2)<=a**9
        assert 2*m*(m+1)<=a**5
        assert 2*(m+1)*F(1,a**18)<F(1,a**10)*(1-4*m*F(1,a**8))
        eta,eps=F(1,a**10),F(1,a**11)
        assert (1-eta)*(1-eps)-(eta+(1-eta)*eps)*a**9>=1-F(2,a)
        count+=1
    print('Checks of simultaneous error budgets',count)

def family():
    # Strictly upper-bound log(10^8) by 19 using exp(19) > 10^8.
    assert sum(F(19**k,factorial(k)) for k in range(34))>10**8
    a=10**8
    Hmax=20*(isqrt(2*a)+1)*19
    assert 3*(a//4)+4*Hmax+6<=a
    print('Family a=10^8, upper H and lower slack',Hmax,a-3*(a//4)-4*Hmax-6)
    for i in range(7):
        a=10**(8+i)
        w=a//4
        for s in (1,2,3,a//8,a//4):
            m=2*a
            rows=(a*(a+1)-m-w*s,m,w)
            assert rows[0]>=m>=w>=2 and s+6<=a
            assert w+a+3*a//4==m
            assert all(t%2==0 and t<=a+1 for t in (w,a,3*a//4))
    print('Determinant degree tests',7*5)

if __name__=='__main__':
    recurrence()
    constants()
    family()

