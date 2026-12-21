"""The character difference for one added box, by integer polynomial division."""
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-lift"))
from column import binary, direct
assert __debug__


def shape(a,b,h):
    assert 1<=h<=a-2 and b>a
    top=a+b-h-1
    c=Counter(range(1,top+1))
    c.update([b-a])
    for r in (a-h-1,b-h-1,h-1):
        c.subtract(range(1,r+1))
    c.subtract([a,b])
    degree=sum((j-1)*v for j,v in c.items())
    assert degree==a*b-h-1-2*(1+h*(h+1)//2+a-h-1)
    assert sum(c.values())==1
    # Each [j] contributes (1-q^j)/(1-q). The net power of 1-q
    # in the denominator is one, removed by the binary Weyl factor.
    p=[1]
    for j in (+c).elements():
        old=p
        p=p+[0]*j
        for i,v in enumerate(old):
            p[i+j]-=v
    for j in (-c).elements():
        for i in range(j,len(p)):
            p[i]+=p[i-j]
        assert not any(p[-j:])
        p=p[:-j]
    assert len(p)==degree+2 and p==[-v for v in reversed(p)]
    def at(w):
        assert (w-degree)%2==0
        return p[(degree-w)//2] if w<=degree else 0
    return {m:at(a*b-h-1-2*m) for m in range(2,(a*b-h-1)//2+1)}


def check():
    n=raw=large=0
    for a in range(3,13):
        for b in range(a+1,2*a+3):
            for h in range(1,a-1):
                d=shape(a,b,h)
                s=binary(a,b,h,1)
                t=binary(b,a,h,1)
                assert s.keys()==d.keys()==t.keys()
                for m,x in d.items():
                    assert t[m]-s[m]==x>=0,(a,b,h,m,x,t[m],s[m])
                    if a<=5 and b<=7:
                        lam=(a*b-m-h-1,m,2)+(1,)*(h-1)
                        assert direct(b,a,lam)-direct(a,b,lam)==x
                        raw+=1
                    n+=1
    print("Differences matched to the mixed formula",n)
    print("Also matched to the ordinary alternant",raw)
    for a,b,h in [(25,26,11),(60,90,31),(100,101,98),(120,180,60)]:
        d=shape(a,b,h)
        m0=next(m for m,x in d.items() if x)
        assert min(d.values())>=0 and d[m0]==1
        print("a b h",a,b,h,"rows",len(d),"first strict",m0,
              "last m",max(d),"last difference",d[max(d)])
        large+=len(d)
    print("Larger evaluations by the product alone",large)


if __name__=="__main__":
    check()
