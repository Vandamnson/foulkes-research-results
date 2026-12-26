"""Family shape, core and row degrees, interpolation and class losses."""
from math import comb
from itertools import combinations_with_replacement as words
from collections import Counter


def family(k,v):
    L,M=(k,0) if not k%2 else (4,v)
    delta=k%2
    E=sum(comb(k,i) for i in range(2,k+1,2))
    d=sum(comb(k-1,i-1) for i in range(2,k+1,2))-1
    assert E==2**(k-1)-1 and d==2**(k-2)-1
    N=(k-4+2*delta)*v+k*d-2*E+delta
    assert N>=0
    a=E+N+2*v+M
    b=a+1
    g=[d+M+v*(j<L)+N*(j==0) for j in range(k)]
    assert a%2 and a-1-g[0]==E-1-d+v>0 and g[-1]==d+v
    rowcounts=[a-1-g[0]]+[s-t for s,t in zip(g,g[1:]+[0])]
    assert min(rowcounts)>=0 and sum(rowcounts)==a-1
    assert sum(n*(a+j) for j,n in enumerate(rowcounts))+delta==a*b
    core=sum((i-1)*comb(k,i) for i in range(2,k+1,2))+(L-2)*v+(k-1)*M-k
    assert core==a-delta and sum(g)==2*a-delta
    assert sum(g)+2*b==2*a-delta+2*b
    if k==5: assert a==6*v+21 and g==[5*v+13]+[2*v+7]*3+[v+7]
    return a,g[0],g[-1]


def losses(k):
    # Scalar core and row spectrum in the fifth roots of unity.
    for y in words(range(5),k):
        sizes=Counter(y)
        if len(sizes)==1: continue
        twice=k*k-sum(j*j for j in sizes.values())
        three=Counter()
        for i,j,l in words(range(5),3):
            num=1
            for val,t in Counter((i,j,l)).items():
                num*=comb(sizes[val],t)
            three[(i+j+l)%5]+=num
        assert sum(three.values())==comb(k,3)
        assert k-max(sizes.values())+4*(comb(k,3)-max(three.values()))>twice
    assert k+2*comb(k,3)>k*(k-1)+2


if __name__=="__main__":
    last=0
    print("k R0 R exponent  sample a first last for v=1")
    for k in range(5,65):
        I=range(1,k+1,2)
        src=sum(comb(k,i) for i in I)
        tgt=sum((i+1)*comb(k,i) for i in I)
        gain=tgt-src-len(I)-k*k-4
        assert src==2**(k-1) and tgt-src==k*2**(k-2)
        assert gain>last
        if k==5: assert gain==8
        last=gain
        for v in (1,2,3,10,100,2**k,10**30): family(k,v)
        if k<=12:
            losses(k)
            print(k,src,tgt,gain,*family(k,1))
    print("family and exponent through k=64, finite-order samples through k=12")
