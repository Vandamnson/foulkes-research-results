"""Shape arithmetic at the constant threshold and the order-one obstruction."""
from certificates import certificate, exponents
from math import gcd


def first(a,N=192):
    r=a-N
    alpha=[r+1,194]+[2]*191+[1]*(r-193)
    assert r>192 and sum(alpha)==2*a and len(alpha)==r
    # Row weights from the two rows of the shifted diagram.
    weights=[0]*r
    for i,w in enumerate((r,192)):
        for j in range(i,i+w):
            weights[i]+=1
            weights[j]+=1
    assert weights==alpha
    lam=[a+x for x in alpha]+[a]*191+[0]
    assert len(lam)==a and sum(lam)==a*(a+1) and lam.count(a)==191
    assert a-sum(y>a for y in lam[:-1])==192
    assert N<a/2 and N<256*((a+N-1)//N)
    print('a',a,'long rows',r,'first two',lam[:2],'count at a',lam.count(a))


if __name__=='__main__':
    for a in (385,387,997,2501,36481,120601):first(a)
    for N in (192,193,257,300,400):
        a=N*(N-2)
        h=[1]*(N-1)+[a-N+1]
        d=exponents(a,N)
        assert all(gcd(*(d[:i]+d[i+1:]))==1 for i in range(N))
        assert d[-1]+h[-1]==a-1 and sum(h)==a
        certificate(d,h,False)
        print('N',N,'order-one repair at a',a)
