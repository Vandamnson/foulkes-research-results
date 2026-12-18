"""Integer character checks for One-two.md, independent of any conjectured sign."""
from pathlib import Path
import sys
from math import gcd
from itertools import product
sys.path.insert(1,str(Path(__file__).resolve().parent.parent/"root-contraction"))
from involution import direct, coeff, partial
from cluster import G,mul,add,hw
from full import clean,ordinary
from probe import divide


def string(j):return (1,)*j


def raw(a,b,k):
    d=b-a
    numerator=mul(mul(string(d),string(k)),mul(G(b,a-k-1),G(b-k-1,k)))
    v=divide(numerator,a)
    assert v and v==v[::-1] and len(v)-1==a*b-2*a-k*k-1
    if d==1:
        assert v==mul(G(a+1,a-k-1),G(a-k,k-1))
    if d==k:
        assert v==mul(string(k),mul(G(b,a-k-1),G(a,k-1)))
    if d>k:
        first=mul(string(k),mul(G(b,a-k-1),G(b-k,k-1)))
        # R_(a,b-k)=G(b-k,a-1)/[a]
        m=mul(mul(string(d-k),string(a-k)),G(a-k,k-1))
        assert clean(mul(add(v,first,-1),string(a)))==mul(m,G(b-k,a-1))
        if gcd(a,b-k)==1 and any(i%2==0 for i in (d-k,a-k,k)):
            assert min(hw(add(v,first,-1)).values(),default=0)>=0
    return v


def main():
    counts=[0]*5
    negative=[]
    for a in range(3,16):
        for b in range(a+1,a+11):
            for k in range(1,a-1):
                v=raw(a,b,k)
                counts[0]+=1
                if min(hw(v).values())<0:negative.append((a,b,k))
                if a<=10 and b-a<=5:
                    nu=(2,)+(1,)*(k-1)
                    one=(1,)*k
                    assert v==clean(add(direct(b,a,nu),direct(a,b,nu),-1))
                    assert direct(a,b,one)==direct(b,a,one)
                    counts[1]+=1
                    if a<=8 and b-a<=3:
                        assert v==clean(add(ordinary(b,a,nu),ordinary(a,b,nu),-1))
                        counts[2]+=1
                counts[3]+=b-a==1
                counts[4]+=b-a==k
            coeff.cache_clear()
            partial.cache_clear()
    print('quotient checks',counts[0])
    print('transverse involution and one-column equalities',counts[1])
    print('cycle and Weyl checks',counts[2])
    print('adjacent and gap-k factorizations',counts[3],counts[4])
    print('negative ordinary differences in sample',negative)
    assert not negative


if __name__=='__main__':
    main()
