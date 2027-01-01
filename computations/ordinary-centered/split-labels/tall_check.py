"""Two Gaussian evaluations and independent ordinary Schur coefficients."""
from math import isqrt
from pathlib import Path
from runpy import run_path
from sys import path

base=Path(__file__).resolve().parents[1]
path.insert(0,str(base/"logarithmic-barrier"))
from example import divide_1_minus, times_1_minus, rectangle

pleth=run_path(str(base/"linear-output"/"characters.py"))["pleth"]


def update(a,up,down):
    b=a[:]
    for v in up: times_1_minus(b,v)
    for v in down: divide_1_minus(b,v)
    return b


def gains(a,K):
    assert 2*K+2<=(a-2)**2 and a>=5
    P=[1]+[0]*(K+a)
    for i in range(2,a): divide_1_minus(P,i)
    I=P[K]
    # G_(a-1,a-1) times 1-x.
    for i in range(a,2*a-1): times_1_minus(P,i)
    source=P[K]
    # Change the rectangle dimensions via factorial ratios.
    p=update(P,[a-2,a-1],[a,a+1])
    first=update(p,[a+2],[1])[K+a-2]
    r=update(p,[a-3],[2*a-2])
    second=update(r,[a-1,a],[1,2])[K+a-5]
    if K>=3: second-=r[K-3]
    assert min(source,first+second,I)>=0
    return I,source,source+first+second


def marked(a,K):
    # Independent formula from twisting the slot representation by det^(-2).
    n=a+1
    d=a-2
    L=a+K-1
    def g(m,w):
        return update(rectangle(m,w,L),[1],[])
    T=update(g(n-2,d),[a,a+1],[1,2])[L]
    T-=update(g(n-1,d),[a-1],[1])[L-1]
    T+=g(n,d)[L-1]
    return g(a,d)[L],g(a,d+1)[L],T


def small():
    checks=full=0
    for a in range(5,32):
        for K in range(((a-2)**2-2)//2+1):
            I,source,J=gains(a,K)
            s0,s1,t=marked(a,K)
            assert (source,J)==(s1-s0,t-s0),(a,K,source,J,s0,s1,t)
            checks+=1
            if a<=9:
                B=K+a+1
                def exact(m,d):
                    lam=(m*d-B-2*(a-2),B)+(2,)*(a-2)
                    return pleth(m,d,lam,0)
                assert (s0,s1,t)==(exact(a,a),exact(a,a+1),exact(a+1,a))
                full+=3
    print("Gaussian agreements",checks,"individual Newton checks",full,flush=True)


if __name__=="__main__":
    assert __debug__
    small()
    print("K a source_gain J I")
    for a in (33,34):
        I,source,J=gains(a,400)
        assert 0<source<J and (J>=I)==(a==34)
        s0,s1,t=marked(a,400)
        assert (source,J)==(s1-s0,t-s0)
        print(400,a,source,J,I)
    print("K a source_gain/I target_gain/I")
    for K in (400,1600,3600,6400,10000):
        lo=isqrt(2*K+1)+3
        for a in (lo,lo*6//5,lo*3//2,lo*9//5):
            I,source,J=gains(a,K)
            print(K,a,f"{source/I:.7g}",f"{J/I:.7g}",flush=True)
