"""Check minimal nonlinear counts and independent binary dimensions by exact weights."""
from collections import Counter
from functools import cache
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"polarized-quotient"))
from mixed import coefficient


@cache
def profiles(total,count,cap):
    if not count:
        return ((),) if not total else ()
    low=max(2,(total+count-1)//count)
    out=[]
    for v in range(low,min(total-2*count+2,cap)+1):
        out.extend((v,)+x for x in profiles(total-v,count-1,v))
    return tuple(out)


def convolve(x,y):
    out=Counter()
    for i,n in x.items():
        for j,m in y.items():
            out[i+j]+=n*m
    return out


@cache
def symmetric_power(v,n):
    # Weight of the second coordinate on Sym^n(Sym^v).
    by=[Counter() for _ in range(n+1)]
    by[0][0]=1
    for j in range(v+1):
        for s in range(1,n+1):
            for old,count in by[s-1].items():
                by[s][old+j]+=count
    return by[n]


def binary(p,parts):
    values=Counter({j:1 for j in range(p+1)})
    for v,m in Counter(parts).items():
        values=convolve(values,symmetric_power(v,m))
    char=Counter()
    for j in range((p+sum(parts))//2+1):
        char[j]=values[j]-values[j-1]
        assert char[j]>=0
    return char


def small():
    # k is the low site count, c is the low cap. Use only the
    # local inequalities needed for the block test and lifting.
    inputs=full=blocks=equal=0
    for k,c in ((15,5),(17,6),(20,8)):
        for n in range(1,4):
            i=k+n
            for q in range(3,k):
                D=n+q
                r=(D+c-2)//(c-1)
                d=i+q
                if min(D-2*(r+1),k-3*(r+1)-c,k-r-1-q,(k-1)*c-2*d)<0:
                    continue
                inputs+=1
                combined=Counter()
                for s in (r,r+1):
                    if s==r:
                        assert (s-1)*(c-1)<D<=s*(c-1)
                    options=profiles(D,s,c-1)
                    assert options
                    for excess in options:
                        w=binary(k-s,tuple(v+1 for v in excess))
                        assert all(w[j]>=1 for j in range(q+1))
                        combined.update(w)
                        blocks+=1
                for j in range(d//2+1):
                    mu=(d-j,j) if j else (d,)
                    available=coefficient(k,c,mu)-coefficient(k-1,c,mu)
                    assert combined[j]<=available,(k,c,n,q,mu,combined[j],available)
                    full+=1
                    equal+=int(available==combined[j]>0)
    print("binary inputs",inputs,"profiles",blocks,"full Schur comparisons",full,
          "positive and tight",equal)


def large():
    seen=0
    for a in [10**12+j for j in range(4000)]+[10**e+37 for e in (16,20,45,80)]:
        c=a//4000
        assert a**412>=(5000*1024*512)**512
        assert (c//1024+1)**512>=factorial(512)*a**100
        for q in ((a+1)//2,3*a//4):
            for n in (10000,a//10**7):
                k=a+1-n
                D=n+q
                r=(D+c-2)//(c-1)
                assert 2000<=r<=3002 and k-3*(r+1)>=c
                assert q<=k-r-1 and D+r+1<=a+1 and D>=2*(r+1)
                assert 2*(a+1+q+n*a)-a<=a*c
                gap=(r+1)*(c-1)-D
                assert c-1<=gap<=2*c-3
                assert (gap-512*(c//1024))//4>c//1024 and (gap+3)//4<=c-3
                seen+=1
    print("large endpoint and rounding checks",seen)


if __name__=="__main__":
    small()
    large()
