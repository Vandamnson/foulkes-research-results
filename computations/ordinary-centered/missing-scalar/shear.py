"""Exact shear filtration, recovery rank and missing-scalar spanning checks."""
from collections import Counter
from itertools import product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'site-differentiation'))
import differential as D
from steps import mult,centered

assert __debug__

def high(f,g,q):
    out=Counter()
    for m,z in f.items():
        # Keep zero-degree sites throughout the shear computation.
        for args in product(*(D.terms(t) for t in m)):
            w=tuple(sorted(u for u,v,c in args))
            a=tuple(map(sum,zip(*(v for u,v,c in args))))
            if sum(a)>g:
                out[w,a]+=z*prod(c for u,v,c in args)
    assert all(sum(a)<=q or not c for (m,a),c in out.items())
    return {k:v for k,v in out.items() if v}

def predicted(s,nu,x,g):
    total=0
    for tau in product(*(range(z,w+1) for w,z in zip(nu,nu[1:]+(0,)))):
        k=sum(nu)-sum(tau)
        if k>g:
            total+=mult(s,s+1,(s+x+k,)+tuple(y for y in tau if y))
    return total

def run(s,nu,g):
    q=nu[0]
    x=s-q
    b=s+g
    p=sum(nu)
    j=q-g-1
    w=2*j+sum(min(j,z) for z in nu)
    assert x>=0 and 2<=g<q and len(nu)<=s-2
    assert x+p+j<(g+1)*(s-w) and p+2*x<=s*(s-3)+g
    big={}
    low={}
    all_diff={}
    killed={}
    n=0
    for h in D.centered(s,s+1,s+x,nu):
        n+=1
        trans=high(h,g,q)
        u=D.insert(all_diff,D.diff(h),trans)
        if u:
            D.insert(killed,u)
        H=D.insert(big,trans,h)
        if not H:
            continue
        assert not high(H,g,q)
        f=D.diff(H)
        if D.insert(low,f) is None:
            G=D.shear(H,b,s,g)
            assert not D.deriv(G,True,True)
            assert all(len(m)==b and all(1<=sum(t)<=s+1 for t in m) for m in G)
            assert D.diff(G)=={((0,)*(1+len(nu)),)*g+v:z for v,z in f.items()}
    assert len(big)==len(killed)==predicted(s,nu,x,g)
    assert n==predicted(s,nu,x,-1)
    assert len(low)==len(all_diff)==centered(s,x,nu)
    print('s',s,'nu',nu,'g',g,'inputs',n,'removed',len(big),'lifted',len(low),flush=True)

if __name__=='__main__':
    for data in [(4,(3,),2),(4,(3,1),2),(4,(4,),3),(5,(3,),2),
                 (5,(3,1),2),(5,(4,),3),(5,(4,1),3),(5,(5,),3),
                 (6,(4,),2),(6,(5,),3)]:
        run(*data)
