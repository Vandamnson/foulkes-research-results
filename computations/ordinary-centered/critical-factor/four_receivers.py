"""GT certificate for part 4 of the theorem in Proof.md. Run from this directory with Python 3.10+."""
import chains as gt
from math import isqrt


def parts(n,t,bound):
    # All decreasing n-tuples >= -8 with sum t and first part <= bound.
    if n==0:
        if not t:
            yield ()
        return
    for h in range(max(-8,-((-t)//n)),min(bound,t+(n-1)*8)+1):
        for tail in parts(n-1,t-h,h):
            yield (h,)+tail


def count_parts(n,t):
    # Independent coefficient of q^t in product_{j=1}^n(1-q^j)^-1.
    a=[1]+[0]*t
    for j in range(1,n+1):
        for x in range(j,t+1):
            a[x]+=a[x-j]
    return a[t]


def restrictions(n):
    return list(parts(3+n,-2*n,40))


def builds(top,prev):
    for lower, vectors in prev.items():
        if all(a>=b>=c for a,b,c in zip(top,lower,top[1:])):
            for v in vectors:
                yield {chain+(top,):c for chain,c in v.items()}


def symmetric(basis,i,deg,method):
    if method=="swap":
        def relation(v):
            return gt.add(gt.swap(i,deg,v),v,-1)
    else:
        # On the two-slot zero weight relative to the mean, FE has
        # eigenvalue s(s+1) at spin s. d=8 before the determinant shift.
        def relation(v):
            out=dict(v)
            for s in range(0,9+deg,2):
                out=gt.add(gt.root(i+1,i,gt.root(i,i+1,out)),out,-s*(s+1))
                if not out:
                    break
            return out
    return gt.impose(basis,relation)


def triple(v,reverse):
    new=dict(v)
    for j in ([1,2,3] if reverse else [3,2,1]):
        new=gt.root(4,j,new)
    return new


def run(p,method):
    assert all(p%t for t in range(2,isqrt(p)+1))
    gt.P=p
    gt.simple.cache_clear()
    print("prime",p,"symmetry",method)
    prev={}
    for r in range(5):
        new={}
        domain=0
        shapes=restrictions(r)
        assert len(set(shapes))==len(shapes)==count_parts(3+r,24+6*r)
        for a in shapes:
            if not r:
                b=[{c:1} for c in gt.chains(a,(0,0,0))]
                domain+=len(b)
                if b:gt.verify(next(iter(b[0])))
                for j in (1,2):
                    b=symmetric(b,j,0,method)
            else:
                b=list(builds(a,prev))
                domain+=len(b)
                if r==1:
                    b=gt.impose(b,lambda v:triple(v,method=="strings"))
                elif b:
                    b=symmetric(b,2+r,-2,method)
            if b:
                new[a]=b
        prev=new
        print("receivers",r,"labels",len(shapes),"restricted dimension",domain,
              "surviving labels",len(prev),"dimension",sum(map(len,prev.values())),
              "positive first parts",sum(k[0]>0 for k in prev),flush=True)
    assert prev and all(k[0]==0 for k in prev)
    for k in sorted(prev):
        print(k,len(prev[k]))


if __name__=="__main__":
    run(1000003,"swap")
    run(1000033,"strings")
