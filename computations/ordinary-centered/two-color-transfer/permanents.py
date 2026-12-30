"""Direct integer permanent check of the two-color mixed coefficients. No use of rank-two projection."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb, factorial
from fractions import Fraction


def bilinear(u, v, z):
    a,b,c=u
    d,e,f=v
    g,h,i=z
    return a*e-b*d, (a*e-b*d)*i+(b*f-c*e)*g+(c*d-a*f)*h


@lru_cache(None)
def permanent(U,V,z):
    """Permanent of the matrix of bilinear pairs as a polynomial in s."""
    if not U:
        return (1,)
    u=U[-1]
    result=[0]*(len(U)+1)
    for v,mult in Counter(V).items():
        a,b=bilinear(u,v,z)
        if a==b==0:
            continue
        q=V.index(v)
        rem=permanent(U[:-1],V[:q]+V[q+1:],z)
        for i,h in enumerate(rem):
            result[i]+=mult*a*h
            result[i+1]+=mult*b*h
    return tuple(result)


def data(p,t):
    n=p//2
    X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
    if t==2:
        tri=[X,Y,(1,1,0)]
        z=[Z]+2*tri+[X]*(n-4)+[Y]*(n-3)
        w=[0,1,1,-1,1,1,-1]+[0]*(p-7)
        A={1,2,3}
        a=1
    else:
        z=[Z,X,(1,0,1)]+[X]*(n-3)+[Y]*n
        w=[1,1,-1,1,-1]+[0]*(p-5)
        A={0,1,2}
        a=t-2
    B={j for j in range(p) if w[j] and j not in A}
    for support in (A,B):
        assert not any(sum(z[j][d]*w[j] for j in support) for d in range(3))
    return z,w,A,a


def direct(p,t):
    z,w,A,a=data(p,t)
    single=double=0
    for u,v in combinations(range(p),2):
        old=[j for j in range(p) if j not in {u,v}]
        for i in old:
            for eu,ev in [(0,1),(1,0),(1,1)]:
                e=t-eu-ev
                if int(u in A)*eu+int(v in A)*ev+int(i in A)*e!=a:
                    continue
                x=w[i]**e*w[u]**eu*w[v]**ev
                if not x:
                    continue
                U=tuple(sorted([z[u]]*(2+eu)+[z[j] for j in old if not eu or j!=i]))
                V=tuple(sorted([z[v]]*(2+ev)+[z[j] for j in old if not ev or j!=i]))
                c=permanent(U,V,z[i])[t]
                # Common multiplier 36 to remove all remaining factorial denominators.
                if eu+ev==2:
                    double+=x*t*(t-1)*c
                else:
                    single-=x*t*3*c
    return single,double


def predicted(p,t):
    n=p//2
    if t==2:
        return 2*(comb(p,2)+p-3)*factorial(p)*Fraction((p+1)*(-1)**(n-2),(p-3)*comb(p-4,n-2))
    u=comb(p,t)+(-1)**t*comb(p-2,t-2)
    if t==3:
        u-=2
    if t==4:
        u+=1+8
    return -t*(t-1)*(-1)**n*factorial(n)**2*u


if __name__=='__main__':
    count=0
    for p in range(10,33,2):
        for t in range(2,p+1):
            s,d=direct(p,t)
            ans=predicted(p,t)
            assert s==0 and d==ans!=0, (p,t,s,d,ans)
            count+=1
        print('p=',p,'all orders 2 through p correct')
    print(count,'checks passed')
