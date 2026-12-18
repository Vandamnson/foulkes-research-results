"""Tests of the endpoint formula and energy polynomial in Proportional.md."""
from fractions import Fraction as Q
from collections import Counter
from functools import cache
from collapse import summands


def check(z):
    q=z**(-2)

    @cache
    def bracket(i):
        if z==1:return Q(i)
        return (z**i-z**(-i))/(z-1/z)

    @cache
    def cn(n,k):
        if k<0 or k>n:return Q(0)
        if k==0:return Q(1)
        return cn(n,k-1)*bracket(n-k+1)/bracket(k)

    @cache
    def un(n,k):return cn(n,k)*z**(-k*(n-k))

    @cache
    def ge(n):return bracket(n)*z**(1-n)

    @cache
    def evaluate(v):
        w=Q(0)
        for i in v:w=q*w+i
        return w*z**(len(v)-1)

    groups=terms=tie=0
    for a in range(3,11):
        for d in range(1,6):
            b=a+d
            for m in range(1,a-1):
                for n in range(1,m+1):
                    old=Counter()
                    for k,j,i,C,v in summands(a,b,m,n):
                        old[i,k]+=z**(C-a*b+m+n)*evaluate(v)
                        terms+=1
                    new=Counter()
                    for k in range(1,n+1):
                        P=min(a,b-k)
                        R=max(a,b-k)
                        for i in range(m-k+2,P+1):
                            groups+=1
                            tie+=k==d
                            V=lambda l:cn(P-l,i)*cn(R+l,i)
                            H=sum(q**(l*(R-P+1+l))*(V(l)-V(l+1)) for l in range(min(k,d)))/V(0)
                            assert 0<H<=1
                            E=i*i+i*k+k*k-(m+n)*(i+k)+a*k+(m*m+m+n*n+n)//2-k-P
                            F=ge(m-n+1)/ge(i-1)
                            L=un(a,i)*un(b-k,i)*un(i-1,m-k+1)*un(i-1,n-k)*un(i+k-2,k)
                            new[i,k]=q**E*F*L*H
                    assert old==new,(a,b,m,n)
    print(z,terms,groups,tie,flush=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    print('z terms endpoint_groups ties')
    for z in [Q(1),Q(3,2),Q(17,16)]:check(z)

