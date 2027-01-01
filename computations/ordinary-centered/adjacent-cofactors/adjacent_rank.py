"""Direct checks of the alternating B operator. Small samples only."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"marked-diagonals"))
from rank_check import rank, labels, chains, simple, add, impose, swap, root, P

def last_swap(n,v):
    # Weights n,n-1 at n,n+1. Project exp(F) exp(-E) to the reversed weight.
    c=(-1)**(n-1)
    j=0
    out={}
    while v:
        a=v
        for _ in range(j+1):
            a=root(n+1,n,a)
        add(out,a,c)
        j+=1
        c=-c*pow(j*(j+1),-1,P)%P
        v=root(n,n+1,v)
    return out

def B(n,v):
    for i in range(1,n):
        v=root(n+1,i,v)
    out=root(n+1,n,v)
    a=last_swap(n,v)
    add(out,a)
    for i in range(n-1,0,-1):
        a=swap(i,n-1,a)
        add(out,a,(-1)**(n-i))
    for i in range(1,n):
        assert not add(swap(i,n-1,out),out)
    return out

def check(n,rows):
    count=nonempty=outside=total=lost=0
    for mu in rows:
        assert sum(mu)==n*n and len(mu)==n-1 and tuple(sorted(mu,reverse=True))==mu
        count+=1
        lam=mu+(0,)
        src=[{ch+(lam+(0,),):1} for ch in chains(lam,(n,)*n)]
        for i in range(1,n):
            src=impose(src,lambda v:add(swap(i,n,v),v))
        if src:
            nonempty+=1
            total+=len(src)
            if mu[-1] < 4: outside+=len(src)
            r=rank(B(n,v) for v in src)
            if r<len(src):
                print('kernel',mu,len(src),r,flush=True)
                lost+=len(src)-r
        simple.cache_clear()
    print('n',n,'labels',count,'nonempty',nonempty,'columns',total,
          'q below 4',outside,'nullity',lost,flush=True)
    assert not lost

if __name__ == "__main__":
    print("prime",P)
    for n in [3,4,5]:
        check(n,labels(n-1,n*n,n*n))
    check(6,[(9,8,7,6,6),(10,8,6,6,6),(10,7,7,6,6),
             (10,7,7,7,5),(9,8,8,7,4),(11,7,7,7,4),(13,6,6,6,5)])
