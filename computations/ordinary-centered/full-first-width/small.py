"""Ordinary multiplicities with fixed tail, by direct monomial enumeration."""
from collections import Counter,defaultdict
from itertools import permutations
from math import comb


def compositions(d,r):
    if r==1:
        yield (d,)
    else:
        for j in range(d+1):
            for tail in compositions(d-j,r-1):
                yield (j,)+tail


def partitions(d,r,cap):
    if not d:
        yield ()
    elif r:
        for j in range(min(d,cap),(d+r-1)//r-1,-1):
            for tail in partitions(d-j,r-1,j):
                yield (j,)+tail


def sign(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])


def grid(N,r):
    # Keep only letters 2,…,r. Letter 1 is determined by total degree.
    base=N*N+2*r+5
    def key(w):
        return sum(base**j*x for j,x in enumerate(w))
    alt=[(key(tuple(p[j]-j for j in range(1,r))),sign(p))
         for p in permutations(range(r))]
    F=defaultdict(Counter)
    M=[{0:1} for _ in range(N+1)] # scalar first letter, all site counts
    for d in range(1,N+1):
        for v in compositions(d,r-1):
            k=key(v)
            for i in range(1,N+1):
                A=M[i]
                for w,h in M[i-1].items():
                    A[w+k]=A.get(w+k,0)+h
        for i in range(1,N+1):
            A=M[i]
            assert sum(A.values())==comb(comb(d+r-1,r-1)+i-1,i)
            for lam in partitions(i*d,min(i,r),i*d):
                w=key(lam[1:])
                mult=sum(e*A.get(w+t,0) for t,e in alt)
                assert mult>=0
                if mult:
                    F[i,d][lam[1:]]=mult
    return F



if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    from dimensions import shapes,I,top
    F=grid(6,5)
    print("n labels equal strict smallest_gap")
    for n in range(3,7):
        gap=[]
        for tau in shapes(n,n-3):
            rho=(n,)+tau
            s,t=F[n-1,n][rho],F[n,n-1][rho]
            assert s==I(n-1,rho)
            assert t==I(n,rho)-top(n,rho)
            gap.append(t-s)
        assert min(gap)>=0
        print(n,len(gap),gap.count(0),len(gap)-gap.count(0),min(gap))
