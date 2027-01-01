"""Differentiate the highest polynomial using truncated Taylor arithmetic."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb

one={(0,0,0):1}
def scalar(n):return {(0,0,0):n}
def plus(*terms):
    r=defaultdict(int)
    for f in terms:
        for u,c in f.items():
            r[u]+=c
    return {u:c for u,c in r.items() if c}

def times(f,g):
    r=defaultdict(int)
    for (i,j,k),c in f.items():
        for (x,y,z),d in g.items():
            if i+x<=1 and j+y<=tmax and k+z<=N:
                r[i+x,j+y,k+z]+=c*d
    return {u:c for u,c in r.items() if c}

def det(a,b):
    return plus(times(a[0],b[1]),times(scalar(-1),times(a[1],b[0])))

def value(h,X,s):
    c=one
    for _ in range(N-s):
        c=times(c,h[0])
    for a,b in combinations(X,2):
        cross=plus(times(h[0],det(a[1:],b[1:])),
                   times(h[1],det((a[2],a[0]),(b[2],b[0]))),
                   times(h[2],det(a,b)))
        c=times(c,plus(det(a,b),times({(0,0,1):1},cross)))
    return c

def shift(v,w,z):
    return [plus(a,times(z,b)) for a,b in zip(v,w)]

def test(n,s):
    global N,tmax
    N=n
    m=n-1
    b=comb(m,2)
    d=n-2
    h=[one,{},one]
    X=[[one,scalar((i+1)**2+1),{}] for i in range(m)]
    e={(1,0,0):1}
    t={(0,1,0):1}
    tmax=1
    base=value(h,X,s)[0,0,s]
    assert base
    val1=val2=0
    for p,x in enumerate(X):
        tmax=1
        Y=X.copy()
        Y[p]=shift(x,h,t)
        val1+=value(shift(h,Y[p],e),Y,s).get((1,1,s),0)
        tmax=2
        Y[p]=h
        val2+=2*value(shift(x,h,t),Y,s).get((0,2,s),0)
    U1=n*m-2*s+(n-s)*(b-s)
    U2=Fraction(2*sum((-1)**(s-j)*comb(m,s-j)*comb(b-d,j)*comb(n-s,2-j)
                      for j in range(3) if 0<=s-j<=d),comb(b,s))
    assert Fraction(val1,base)==U1 and Fraction(val2,base)==U2
    delta=U1-U2-Fraction(2*n*(n+1),m)
    assert delta!=0 and (n==5 or delta>0)
    return delta

for n in (5,7,9,11):
    gaps=[test(n,s) for s in range(n+1)]
    print("n",n,"direct derivatives",2*len(gaps),"minimum absolute gap",min(map(abs,gaps)))
    if n==5:
        print("signed gaps",*gaps)
