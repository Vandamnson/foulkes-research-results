"""Symbolic cubic covariants and the polarization placement coefficients."""
from collections import Counter
from math import factorial


def mul(P,Q):
    R=Counter()
    for x,s in P.items():
        for y,t in Q.items():
            R[tuple(sorted(x+y))]+=s*t
    return {x:c for x,c in R.items() if c}


def act(P,step):
    Q=Counter()
    for x,c in P.items():
        for j,i in enumerate(x):
            if 0<=i+step<=3:
                y=x[:j]+(i+step,)+x[j+1:]
                Q[tuple(sorted(y))]+=c*(i if step<0 else 3-i)
    return {x:c for x,c in Q.items() if c}


def form(s):
    return {tuple("ABCD".index(a) for a in k):c for k,c in s.items()}


H=form({"AC":1,"BB":-1})
T=form({"AAD":1,"ABC":-3,"BBB":2})
D=form({"AADD":1,"ABCD":-6,"ACCC":4,"BBBD":4,"BBCC":-3})


def check(M,e):
    n=M-3-e
    j=n%2
    i=(n-3*j)//2
    assert i>=0
    P={(0,)*e:1}
    for cov in [H]*i+[T]*j: P=mul(P,cov)
    # The marked test is scaled by four.
    sym=mul(P,D)
    assert not act(sym,-1)
    for _ in range(e): sym=act(sym,1)
    coef=3**e*factorial(e)*4*(-1)**i*2**j
    assert sym[(1,)*M+(3,)]==coef
    marked=Counter()
    for x,c in D.items():
        for h,v in enumerate(x):
            for y,b in mul(P,{x[:h]+x[h+1:]:c}).items(): marked[y,v]+=b
    for _ in range(e):
        new=Counter()
        for (x,z),b in marked.items():
            for y,c in act({x:b},1).items(): new[y,z]+=c
            if z<3: new[x,z+1]+=b*(3-z)
        marked=new
    assert marked[(1,)*M,3]==coef
    assert marked[(1,)*(M-1)+(3,),1]==3*coef


if __name__=="__main__":
    assert all(not act(Q,-1) for Q in [H,T,D])
    for e in range(7):
        for M in range(e+5,e+13): check(M,e)
        print("e",e,"M",e+5,"through",e+12,"both tests passed")
