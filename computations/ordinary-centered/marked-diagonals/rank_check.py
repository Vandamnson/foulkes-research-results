"""Direct modular tests of one omitted slot using the rational Gelfand-Tsetlin formulas."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent / "critical-factor"))
from chains import root, chains, add, swap, P

def labels(k,n,l):
    if k==0:
        if not n:yield ()
    else:
        for u in range((n+k-1)//k,min(n,l)+1):
            for v in labels(k-1,n-u,u):
                yield (u,)+v

def rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            k = max(v)
            if k not in pivots:
                pivots[k] = add({},v,pow(v[k],-1,P))
                break
            add(v,pivots[k],-v[k])
    return len(pivots)

from chains import impose, simple
def sym(n,b,chosen):
    total=0
    count=0
    defects=[]
    for lam in chosen:
        assert len(lam)==n and sum(lam)==n*b-1 and all(u>=v for u,v in zip(lam,lam[1:]))
        a=(b,)*(n-1)+(b-1,)
        src=[{ch+(lam+(0,),):1} for ch in chains(lam,a)]
        for i in range(1,n-1):
            src=impose(src,lambda v:add(swap(i,b,v),v,-1))
        if not src:continue
        count+=1
        total+=len(src)
        def L(v):
            for j in range(1,n):v=root(n+1,j,v)
            u=dict(v)
            for i in reversed(range(1,n)):
                v=swap(i,b-1,v)
                add(u,v)
            return u
        r=rank(L(v) for v in src)
        if r!=len(src):
            defects.append((lam,len(src),len(src)-r))
            print("kernel",n,b,lam,len(src),len(src)-r,flush=True)
        simple.cache_clear()
    print('n',n,'b',b,'tested',len(chosen),'nonempty',count,'columns',total,'nullity',sum(d for _,_,d in defects),flush=True)
    return defects

if __name__ == "__main__":
    for n in [3,4,5]:
        b=n
        group=[lam for lam in labels(n,n*b-1,n*b) if n<5 or lam[-2]>=4]
        assert not sym(n,b,group)
    for b,L in [(6,[(7,7,7,7,7),(8,7,7,7,6),(19,4,4,4,4),(8,8,7,6,6),(8,8,7,7,5),(8,8,8,7,4),(9,7,7,6,6),(11,6,6,6,6),(15,5,5,5,5)]),
                (7,[(9,8,8,8,8),(10,8,8,8,7),(17,6,6,6,6)])]:
        assert not sym(6,b,[lam+(0,) for lam in L])
    # Negative control one below the degree range.
    assert sym(4,3,list(labels(4,11,11)))==[((5,4,1,1),1,1),((7,3,1,0),2,1)]
