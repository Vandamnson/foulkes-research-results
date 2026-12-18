"""Cross-check the two finite bounds, including the uncapped upper space."""
from collections import Counter
from functools import cache
from math import factorial
from pathlib import Path
import sys

base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'scalar-sites'))
from dimensions import term
from spaces import uncentered,centered,scalar,cycledata,mult,cap

@cache
def U(a,eta,t,w):
    n=a-2
    numerator=sum(size*uncentered(cyc,eta)*sum(scalar(cyc,t,t))*sum(scalar(cyc,w,w))
                for cyc,size in cycledata(n))
    value,r=divmod(numerator,factorial(n))
    assert r==0 and value>=0
    return value

@cache
def raw(n,H,x,y,z,t):
    # Weight counts from Newton's formula. One atom is one occupied site.
    if min(x,y,z,t)<0 or x+y>n*H or x+y+z+t<n:return 0
    if n==0:return int(x+y+z+t==0)
    s=0
    for k in range(1,n+1):
        for i in range(0,min(x,k*H)+1,k):
            for j in range(0,min(y,k*H-i)+1,k):
                for f in range(0,z+1,k):
                    for g in range(0,t+1,k):
                        if i+j+f+g:
                            s+=raw(n-k,H,x-i,y-j,z-f,t-g)
    assert s%n==0
    return s//n

def free(n,H,r1,r2,eta):
    z,t=eta+(0,)*(2-len(eta))
    # Multiply by both rank-two Weyl denominators.
    v=sum((-1)**(i+j)*raw(n,H,r1+i,r2-i,z+j,t-j)
          for i in range(2) for j in range(2))
    assert v>=0
    return v

def main():
    st=Counter()
    best=None
    for a in range(5,14):
        for eta in [(),(1,),(2,),(1,1),(2,1),(2,2),(3,1)]:
            for w in range(3,a+3):
                nu=(w,)+eta
                z=0
                for t in range(4):
                    m=a+t+1
                    v=term(nu,0,a,t)
                    assert 0<=v<=U(a,eta,t,w)
                    z+=v
                    st['individual upper comparisons']+=1
                    if m<w or 2*m+sum(nu)>a*(a+1):continue
                    c=cap(a,m,nu)
                    assert c<=z<=(t+1)*U(a,eta,t,w)
                    st['cap projection comparisons']+=1
            u=max(eta,default=0)
            for H in (1,2,3):
                E=next(e for e in (2,4,6) if e>=u and 2*e>H+u)
                for r1 in range(5,min((a-2)*H,12)+1):
                    for r2 in range(r1-4):
                        if r1+r2>(a-2)*H:continue
                        f=free(a-2,H,r1,r2,eta)
                        for extra in (0,1):
                            w=r1+3*E+extra
                            for m in (w,w+1):
                                mu=(m,w)+eta
                                D=centered(a+1,mu)-centered(a,mu)
                                assert 0<=f<=D
                                st['three-site lower bounds']+=1
                                st['positive free multiplicities']+=int(f>0)
                                st['positive with two Y rows']+=int(f>0 and len(eta)==2)
                                if best is None or f>best[0]:best=f,D,a,m,w,eta,H,E,r1,r2
    for k,v in sorted(st.items()):print(k,v)
    print('Example (free,D,a,m,w,eta,H,E,r1,r2)',best)
    print('Adjacent family (a,b,s,S,Z,D,D-Z,T if computed)')
    for a in (5,7,9,11,13,15):
        b=a+1
        for s in sorted({1,a-3}):
            nu=(b,)+(2,)*s
            mu=(b,)+nu
            S=centered(a,mu)
            D=centered(b,mu)-S
            Z=centered(a,nu)
            assert Z==cap(a,b,nu) and min(S,Z)>0
            T=None
            if sum(nu)<=12:
                assert S==mult(a,b,b,nu)
                T=mult(b,a,b,nu)
                assert T-S>=D-Z and T>S
            print((a,b,s,S,Z,D,D-Z,T),flush=True)

if __name__=='__main__':main()
