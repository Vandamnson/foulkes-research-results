"""Check the last-letter projection by old-slot branching."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "critical-factor"))
from chains import root, chains, add, swap, P, simple, impose, nullspace

def labels(k,n,l):
    if k==0:
        if not n:yield ()
    else:
        for u in range((n+k-1)//k,min(n-k+1,l)+1):
            for v in labels(k-1,n-u,u):
                yield (u,)+v


def test(n,b,subset=None):
    total=0
    count=0
    defects=[]
    for lam in labels(n,n*b,n*b) if subset is None else subset:
        simple.cache_clear()
        a=(b,)*n
        src=[{ch+(lam+(0,),):1} for ch in chains(lam,a)]
        for i in range(1,n):
            src=impose(src,lambda v:add(swap(i,b,v),v,-1))
        if not src:continue
        count+=1
        total+=len(src)
        assert len(lam)==n and sum(lam)==n*b and lam[-1]>0
        t=min(n,lam[-1])
        q,rem=divmod(b-(n-1),n-1)
        exc=(n%2==1 and q>=2 and q%2==rem==0 and
             lam==(q*n+n-1,)*(n-1)+(n-1,))

        def transfer(v):
            for j in range(1,n+1):
                v=root(n+1,j,v)
            return v

        cols=[transfer(v) for v in src]

        def loss(h):
            low=lam[-1]-h
            return sum(1 for _ in nullspace(
                {ch:c for ch,c in v.items() if ch[-2][-1]<=low}
                for v in cols))

        lost=loss(t)
        assert lost==int(exc),(lam,n,b,len(src),lost)
        if lost:
            assert loss(t-1)==0
            defects.append(lam)
    assert subset is None or defects==subset
    print(n,b,count,total,defects,"*" if subset else "-",flush=True)


if __name__=="__main__":
    assert __debug__
    print("prime",P)
    print("n b types source lost_labels restricted")
    for n,end in ((2,9),(3,12),(4,7),(5,5)):
        for b in range(n,end+1):
            test(n,b)
    for n,q in ((3,6),(5,2),(5,4),(7,2)):
        test(n,(n-1)*(q+1),[(q*n+n-1,)*(n-1)+(n-1,)])
