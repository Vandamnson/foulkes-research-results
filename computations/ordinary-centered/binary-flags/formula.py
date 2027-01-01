"""Direct finite tests of the source and target formulas in Flags.md."""
from primitive import *
from math import factorial
from itertools import product as cartesian
from fractions import Fraction
from functools import reduce
from operator import mul
def zero(h):
    return (0,)*h
def atoms(rank,maxp):
    return [t for p in range(maxp+1) for t in monomials(p,rank)]
def plus(a,b):return tuple(i+j for i,j in zip(a,b))
def times(P,Q,c,O):
    Z=Counter()
    for a,x in P.items():
        for b,y in Q.items():
            if a[0]+b[0]>O:continue
            m=plus(a,b)
            if any(i>j for i,j in zip(m[1:],c)):continue
            Z[m]+=x*y
    return {t:m for t,m in Z.items() if m}
def single(U,w,sign=1):
    Z=Counter(U)
    for t,m in U.items():Z[plus(t,w)]+=sign*m
    return {t:m for t,m in Z.items() if m}
def multint(P,e):return {a:x*e for a,x in P.items()}
def free(G,c,O):
    P={zero(len(c)+1):1}
    for w in G:
        Q=Counter(P);m=Counter(P)
        while m:
            m=times(m,{w:1},c,O)
            Q.update(m)
        P=dict(Q)
    return P
def parts(n,cap=None):
    if n==0:
       yield ();return
    for i in range(min(n,cap or n),0,-1):
       for o in parts(n-i,i):yield (i,)+o
def aut(h):
    return reduce(mul,(t**r*factorial(r) for t,r in Counter(h).items()),1)
@cache
def center(n,c,O):
    Z=Counter()
    for d in parts(n):
        P=free([(s,)+zero(len(c)) for s in d]+[(0,)+tuple(s*int(i==k) for k in range(len(c))) for s in d for i in range(len(c))],c,O)
        Z.update(multint(P,Fraction(1,aut(d))))
    for w in monomials(1,len(c)+1):
        Z=times(Z,{zero(len(w)):1,w:-1},c,O)
    assert all(x.denominator==1 and x>=0 for x in Z.values())
    return Z
@cache
def coinv(n,c):
    O=n*(n-1)//2
    Z=Counter()
    for d in parts(n):
        P=free([(s,)+zero(len(c)) for s in d]+[(0,)+tuple(s*int(i==k) for k in range(len(c))) for s in d for i in range(len(c))],c,O)
        for i in range(1,n+1):
            P=times(P,{zero(len(c)+1):1,(i,)+zero(len(c)):-1},c,O)
        for w in monomials(1,len(c)):
            P=times(P,{zero(len(c)+1):1,(0,)+w:-1},c,O)
        Z.update(multint(P,Fraction(1,aut(d))))
    assert all(x.denominator==1 and x>=0 for x in Z.values())
    return {(-v[0]-sum(v[1:]),)+v[1:]:m for v,m in Z.items() if m}
def coeff(P,x,nu):return sum(e*P.get((x,)+plus(nu,w),0) for w,e in shifts(len(nu)))
@cache
def source(a,j,k,nu,O):
    n=j+k
    D=coinv(n,nu)
    U=max(0,O+n*(n-1)//2+sum(nu))
    I=center(a-n,nu,U)
    L=free([(d,)+zero(len(nu)) for d in range(1,k+1)],nu,U)
    return times(times(D,I,nu,O),L,nu,O)
@cache
def target(a,j,nu,O):
    mixed=[(-d,)+u for d in range(j,0,-1) for r in range(1+int(d==1),a-j+d+1) for u in monomials(r,len(nu))]
    pluslist=[u for r in range(2,a-j+1) for u in monomials(r,len(nu)+1)]
    return free(mixed+pluslist,nu,max(O,0))
def examine_label(a,b,lam,j,R):
    A,B,*nu=lam
    if len(nu)==2 and nu[1]==0:return
    nu=tuple(nu)
    x=B-j*b
    C=j*(j-1)//2
    M=sum(max(a-2*i,0) for i in range(j))
    if A-B<M-1 or B-nu[0]<C-1 or b<nu[0]+j-1:return
    # Use Weyl extraction after evaluating a symmetric character. Every
    # weight needed at s_nu lies componentwise below (nu_1,...,nu_1),
    # after sorting, except weights outside that box. Expand to include
    # all possible shifted weights, including the outside weights.
    cap=tuple(r+len(nu)-1-i for i,r in enumerate(nu))
    S=F(a,b,lam,False,j)
    T=F(a,b,lam,True,j)
    terms=[]
    for k in range(a-j):
        u=x-k*b-k*(k+1)//2
        I=source(a,j,k,cap,max(0,u))
        terms.append((-1)**k*coeff(I,u,nu))
    assert S==sum(terms),(a,b,lam,j,S,terms)
    R['source',j]+=1
    R['correction',j]+=int(any(terms[1:]))
    if j<a and b>=x+omega(j,nu):
        P=target(a,j,cap,max(0,x))
        H=coeff(P,x,nu)
        assert H==T and S==terms[0] and H>=S,(a,b,lam,j,S,T,H,terms)
        R['target',j]+=1
        R['positive source',j]+=int(S>0)
    assert T>=0
if __name__=='__main__':
    R=Counter()
    for a,b,h in [(3,5,3),(4,6,3),(5,8,3),(6,8,3),(7,9,3),(8,9,3),(4,5,4),(5,6,4)]:
        for lam in partitions(a*b,h):
            for j in range(1,min(a,5)+1):examine_label(a,b,lam,j,R)
        print('checked',a,b,h,flush=True)
        for z in (P,F,pleth,source,target,center):z.cache_clear()
    for k,v in sorted(R.items()):print(*k,v)
    a,b,lam=5,8,(23,11,6)
    print('obstruction',a,b,lam)
    for j in range(5):
        print('order',j,'source',F(a,b,lam,False,j),'target',F(a,b,lam,True,j))
