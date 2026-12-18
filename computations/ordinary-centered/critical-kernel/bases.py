"""Base cases for excess n+1. Test all highest vectors and the subspace off the longest profile."""
from pivots import pp,nullspace,columns,values,Eliminate,P,special
from math import isqrt

def check(n,omit):
    D=n+1
    count=total=high=removed=0
    survivors=[]
    maxl=D//2
    for x in range(n,2*n+2):
        for tail in pp(2*n+1-x,x,maxl):
            lam=(x,)+tail
            cols=[(a,)+b for a,b in columns(n,D,lam) if not omit or len(b)<maxl]
            if not cols:continue
            count+=1
            total+=len(cols)
            h=nullspace(cols)
            if not h:continue
            high+=len(h)
            ind={w:i for i,w in enumerate(cols)}
            c=[(w[0],w[1:]) for w in cols]
            e=Eliminate()
            for i,row in enumerate(values(n,lam,c,98471+51*x+n,P)):
                e.add({j:sum(a*row[ind[w]] for w,a in f.items()) for j,f in enumerate(h)})
                if i==len(h)+4:break
            k=len(h)-len(e.rows)
            allowed=int(lam==(n+1,n))
            if not omit:allowed+=int(len(lam)<=2)+int(lam in special(n))
            # Known relations give a hard lower bound even after reduction.
            # This also catches a switch from polarization to plain coefficients.
            lower=int(lam==(n+1,n))+int(not omit and len(lam)<=2)
            assert lower<=k==allowed,(n,lam,k,lower,allowed)
            if k:survivors.append((lam,k))
            removed+=len(e.rows)
    print(n,omit,count,total,high,removed,high-removed,flush=True)
    print('upper bounds',*survivors)

if __name__=='__main__':
    assert all(P%i for i in range(2,isqrt(P)+1))
    print('prime',P)
    print('n omit-longest types cols highest removed residual')
    for n in (5,6):
        for omit in (False,True):check(n,omit)
