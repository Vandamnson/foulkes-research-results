"""Finite prices, evaluations of the alternating polynomial, and small labels."""
from itertools import product
from math import comb,prod,factorial
from criterion import dot,cheapest,excludes,data
from verify import exact
from check import det
assert __debug__


def parameters(d,m):
    return comb(m+d,d),comb(m+d,d+1)


def label(a,b,d,L,s):
    return (a*b-a+1-d*(L+s),)+(L+s+1,)*d+(1,)*(a-d-1)


def prices():
    checked=extra=equal=0
    for d in (2,3,4,5):
        for m in range(d,1+{2:40,3:16,4:10,5:8}[d]):
            a,L=parameters(d,m)
            p=(m,)*(d-1)+(m+1,)
            val,u,uniq=cheapest(a-1,p)
            assert val==(d*m+1)*L-m*(m+1) and uniq and u==(L,)*(d-1)+(L-m,)
            assert cheapest(a-1,(1,)*d)[0]==d*L-m
            for s in range(0,(a-m)*(m+1)//(d*m+1)+1,2):
                assert m+s<=a
                b=a+1
                lam=label(a,b,d,L,s)
                if lam[0]<lam[1]: continue
                mu,eta,theta,M=data(a,b,lam)
                assert M==a-1 and eta==(1,) and mu==(L+s,)*d
                checked+=1
                if theta is not None:
                    slack=val-dot(theta,p)
                    assert slack==(m+1)*(a-m)-(d*m+1)*s>=0
                    if slack==0:
                        assert u!=theta and excludes(a-1,theta,p)
                        equal+=1
                    if a-m-d*s<0: extra+=1
                    if (d,m,s)==(2,14,54):
                        assert lam[:3]==(13173,615,615)
                        assert a-m-d*s==-2 and slack==24
                        print('Example:',(a,b,lam[:3],len(lam)-3),'slacks',a-m-d*s,slack)
    print('Family labels:',checked,'beyond unit prices:',extra,'weighted ties:',equal)


def evaluate(m,d,s):
    pts=sorted((v for v in product(range(m+1),repeat=d) if sum(v)<=m),key=sum)
    a,L=parameters(d,m)
    assert len(pts)==a

    def value(P):
        V=det([[prod(i**k for i,k in zip(z,u)) for u in pts] for z in P])
        cols=[[1]+list(v) for v in P]
        aC=det([[sum(z[i]*z[j] for z in cols) for j in range(d+1)] for i in range(d+1)])
        return V,aC,V*aC**(s//2)

    V,G,t=value(pts)
    assert V==prod(factorial(k) for v in pts for k in v)
    assert t>0 and G>0
    assert value(pts[1::-1]+pts[2:])==(-V,G,-t)
    assert value([tuple(x-1 for x in v) for v in pts])==(V,G,t)
    assert value([(2*v[0]+v[1],)+v[1:] for v in pts])==(2**L*V,4*G,2**(L+s)*t)
    print('Polynomial evaluations:',(m,d,s),'sites',a,'positive, alternating, translation, determinant')


def small():
    for m in (2,3):
        d=2
        a,L=parameters(d,m)
        b=a+1
        for s in range(0,(m+1)*(a-m)//(d*m+1)+1,2):
            lam=label(a,b,d,L,s)
            S,A,T,B=exact(a,b,1,lam)
            assert 1<=S<=A<=T==B
            print('Small (a,b,s):',(a,b,s),'(S,Ia,T,Ib):',(S,A,T,B))


if __name__=='__main__':
    prices()
    for m,d in ((2,2),(3,2),(3,3),(4,3)): evaluate(m,d,2)
    small()
