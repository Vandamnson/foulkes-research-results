"""Ordinary comparisons by the single excessive site formula and direct plethysm."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'marked-restriction'))
from boundary import centered,pleth

assert __debug__

def counts(n,c,B,nu):
    q=nu[0]
    assert B+q<=2*c+1
    assert 2*B+sum(nu)<=n*c
    return centered(n,0,(B,)+nu)-sum(centered(n-1,j,nu) for j in range(B-c))

def check(a,b,B,nu,stats,direct=False):
    q=nu[0]
    x=B-b
    s=x+q
    g=b-s
    durfee=sum(i<=w for i,w in enumerate(nu,1))
    caseA=B+q+max(durfee,2)<=2*a+2
    caseB=3*B+q<=4*a+3
    assert caseA or caseB
    assert B>=b>a and q>=2 and g>=1
    S=counts(a,b,B,nu)
    T=counts(b,a,B,nu)
    assert T>=S>=0,(a,b,B,nu,S,T)
    stats['labels']+=1
    stats['strict']+=int(T>S)
    stats['A only']+=int(caseA and not caseB)
    stats['B only']+=int(caseB and not caseA)
    stats['past missing-scalar (1)']+=int(B+2*q>2*a+3)
    if g>=2:
        assert s<=a-1 and (durfee<=g or durfee>=2*x+2)
        J=T-counts(b-1,a,B,nu)
        assert J>=S-counts(a,b-1,B,nu)==centered(a-1,x,nu)
    else:
        assert B==b==a+1 and q==a
        stats['g=1']+=1
    if direct:
        lam=(a*b-B-sum(nu),B)+nu
        assert pleth(a,b,lam,0)==S and pleth(b,a,lam,0)==T
        stats['direct']+=1
    return S,T

def run(a):
    stats=Counter()
    for q in range(2,a+1):
        for i in range(a-2):
            for sub in combinations_with_replacement(range(1,q+1),i):
                nu=(q,)+sub[::-1]
                durfee=sum(j<=w for j,w in enumerate(nu,1))
                top=max(2*a+2-q-max(2,durfee),(4*a+3-q)//3)
                for B in range(a+1,top+1):
                    for b in range(a+1,B+1):
                        check(a,b,B,nu,stats,a<=6)
    print('a',a,dict(stats),flush=True)

if __name__=='__main__':
    for a in range(4,9):
        run(a)
        pleth.cache_clear()
        centered.cache_clear()
    for a,B,nu in [(8,10,(6,)),(10,13,(7,4)),(11,14,(7,5,3)),(12,15,(9,))]:
        b=a+1
        S,T=check(a,b,B,nu,Counter(),True)
        print(a,b,(a*b-B-sum(nu),B)+nu,'S T',S,T,flush=True)
        pleth.cache_clear()
