"""Exact inverse collision probability at equal means and a closed-form support bound."""
from fractions import Fraction as Q
from math import ceil,floor,log,comb
assert __debug__


def exact(m,theta):
    J=m*theta
    l=ceil((m+2)*theta)
    a=comb(m+l,l)
    b=m*comb(m+l,l-1)
    c=b+(m*(m+1)*comb(m+l,l-2) if l>=2 else 0)
    z=(c-J*b)/(b-J*a)
    assert l<z<=l+1
    den=a*z-b
    D=den/(z-J)
    n=floor(J)
    assert D>=comb(m+n,n)
    if l<=200:
        g=[comb(m+j-1,j) for j in range(l+1)]
        assert (a,b,c)==tuple(sum(j**s*h for j,h in enumerate(g)) for s in range(3))
        assert den==sum((z-j)*x for j,x in enumerate(g))
        prob=[(z-j)/den for j in range(l+1)]
        assert sum(x*p for x,p in zip(g,prob))==1
        assert sum(j*x*p for j,(x,p) in enumerate(zip(g,prob)))==J
        assert sum(x*p*p for x,p in zip(g,prob))==1/D
        assert D<=sum(x*max(0,J+1-j)**2 for j,x in enumerate(g))
    return D


if __name__=="__main__":
    count=0
    for m in range(1,51):
        for theta in (Q(1,20),Q(1,5),Q(1,2),Q(1),Q(3,2),Q(2)):
            D=exact(m,theta)
            for rho in (Q(1,2),Q(1,32),Q(1,10**4)):
                assert (1-rho)**m*D<=exact(m,(1-rho)*theta)<=D
                count+=1
    print("exact two-sided thinning bounds",count)
    for theta in (Q(1,4),Q(1),Q(3,2)):
        h=(1+theta)*log(1+theta)-theta*log(theta)
        for m in (10,50,100,500,1000):
            D=exact(m,theta)
            x=log(D.numerator)-log(D.denominator)
            print("mean",theta,"m",m,"log D - m H + (log m)/2",format(x-m*h+log(m)/2,".5f"))
