"""Compute the contribution at z=1 directly and check the finite identity."""
from collections import Counter
from functools import cache
from double import grid, data, sites, initial, expand, reference, answer, splits
assert __debug__


@cache
def free(d,h,j,M,Q,P,L):
    # Euler recurrence by total transverse degree. The two unmarked
    # geometric unit factors are removed before computing the product.
    size=h+j+M+Q+sum(P)+sum(L)
    if size==0:
        return 1
    total=0
    for t in range(1,size+1):
        for a,b in ((0,0),(1,0),(0,1),(1,1)):
            if t*a>h or t*b>j:
                continue
            sign=1 if a==b or t%2 else -1
            for i,p in splits(P,t):
                for k,l in splits(L,t):
                    cap=d+k-i+b-a
                    for x in range(min(cap,M//t)+1):
                        for u in range(min(cap-x,Q//t)+1):
                            if a==b and i+k+x+u==0:
                                continue
                            deg=a+b+i+k+x+u
                            total+=sign*deg*free(d,h-t*a,j-t*b,M-t*x,Q-t*u,p,l)
    assert total%size==0 and total>=0
    return total//size


def principal(lam,n,c,r):
    f=initial(n,lam,r,"no-root")
    for i,j in ((0,-1),(1,-1),(1,0)):
        for key,v in list(f.items()):
            w=list(key)
            w[i]-=1
            if j>=0:
                w[j]+=1
            f[tuple(w)]-=v
    expand(f,2)
    expand(f,3)
    return sum(v*free(c-r,h,j,M,Q,p,l) for (M,Q,h,j,p,l),v in f.items()
               if v and min(h,j,M,Q)>=0)


def main():
    tally=Counter()
    first=None
    for n,c in ((5,4),(5,5),(6,4),(6,5),(6,6),(7,4)):
        r=2
        for lam in grid(n,c,r,3,12):
            h,j,p,l=data(n,lam,r)
            cost=lam[1]+lam[2]-2*r+h+j+sum(p)+sum(l)
            if cost>n+3:
                continue
            value=principal(lam,n,c,r)
            assert value>=0
            target=reference(lam,n,c)
            assert target==answer(lam,n,c,r)
            if n>=cost:
                assert value==target,(n,c,lam,value,target)
                tally["stable comparisons"]+=1
                tally["positive stable values"]+=value>0
                tally["exactly at cutoff"]+=n==cost
                tally["small labels at cutoff or above"]+=bool(p or l)
            else:
                tally["below cutoff"]+=1
                tally["different below cutoff"]+=value!=target
                if value!=target and first is None:
                    first=(n,c,lam,target,value,cost)
        sites.cache_clear()
    for k,v in sorted(tally.items()):
        print(k,v)
    print("n c shape ordinary stable cutoff",*first)
    assert min(tally.values())>0


if __name__=="__main__":
    main()
