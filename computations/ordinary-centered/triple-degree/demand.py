"""Conservative bound for the lost multiplicities at q=p+2 and the next increment."""
from collections import Counter
from functools import cache
from itertools import product

def parts(n,m=None):
    if not n:yield ()
    else:
        for i in range(min(m or n,n),0,-1):
            for rho in parts(n-i,i):yield (i,)+rho

@cache
def up(lam,d):
    """Pieri multiplication."""
    out=[]
    for b in product(*(range(min(d,i-j)+1) for i,j in zip(lam,lam[1:]+(0,)))):
        if sum(b)<=d:out.append(tuple(x for x in (lam[0]+d-sum(b),)+tuple(i+j for i,j in zip(lam[1:]+(0,),b)) if x))
    return tuple(out)

def add(tensor,d):
    out=Counter()
    for lam,n in tensor.items():
        if n:
            for mu in up(lam,d):out[mu]+=n
    return out

def down(mu):
    for i,j in enumerate(mu):
        if i+1==len(mu) or j>mu[i+1]:
            yield tuple(k for k in mu[:i]+(j-1,)+mu[i+1:] if k)

def lost(p,later=False):
    r=p-2
    ans=add(add({(r-1,2):1},r),1)
    W={(r,):2,(r-2,2):1}
    thick=add(add(W,r),2)
    full=add(W,p)
    for z,k in full.items():thick[z]-=k
    assert min(thick.values())>=0
    ans.update(thick)
    if later:ans.update(add({(p-1,2):2},p-3))
    losses={mu:v for mu,v in ans.items() if len(mu)>1 and mu[1]>=2 and v}
    assert all(sum(mu)==2*p-2 and sum(mu[2:])<=4 and len(mu)<=4 for mu in losses)
    return losses

def targets(p,later=False):
    r=p-2
    demand=Counter()
    for lam,v in lost(p,later).items():
        if later:
            for mu in {m for t in down(lam) for m in down(t)}:demand[mu]+=v
        else:
            for mu in up(lam,1):demand[mu]+=v
    missed=(p-1,p-2)
    if later:demand.update(down(missed))
    else:demand.update({m for t in up(missed,1) for m in up(t,1)})
    out={mu:v for mu,v in demand.items() if len(mu)>1 and mu[1]>=2}
    assert all(sum(mu)==2*r+(0 if later else 3) and sum(mu[2:])<=5 and len(mu)<=5 for mu in out)
    return out

if __name__=='__main__':
    for p in (10,15,20,24,30,60,100):
        for later in (False,True):
            d=targets(p,later)
            print(p,int(later),len(d),max(d.values()),sum(d.values()),
                  max(d,key=d.get))
