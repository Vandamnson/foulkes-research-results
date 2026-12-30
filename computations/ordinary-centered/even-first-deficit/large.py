"""Boundary finite checks for P+s=a+1, L>=s, a even."""
from small import *
from small import twoY as orig

def determinant(M):
    if not M:
        return 1
    rows = [r[:] for r in M]
    n=len(rows)
    det=1
    sign=1
    for i in range(n-1):
        if not rows[i][i]:
            j=next((k for k in range(i+1,n) if rows[k][i]),None)
            if j is None:
                return 0
            rows[j],rows[i]=rows[i],rows[j]
            sign=-sign
        v=rows[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                rows[j][k]=(v*rows[j][k]-rows[j][i]*rows[i][k])//det
        det=v
    return sign*rows[-1][-1]

import small
small.determinant=determinant

SZ=256
BASE=1<<SZ

@cache
def weight(step,r):
    return sum(1<<(i*step*SZ) for i in range(r+1))

@cache
def positive_slots(n, alpha):
    if n==0:
        return 1 if not alpha else 0
    if len(alpha)>n or sum(alpha)<n:
        return 0
    if n==1:
        return weight(1,sum(alpha))
    acc=0
    for step in range(1,n+1):
        for r,nu,sgn in strips(alpha,step):
            if r==0 or len(nu)>n-step or sum(nu)<n-step:
                continue
            c=positive_slots(n-step,nu)
            if c:
                acc+=sgn*c*weight(step,r)
    assert acc>=0 and acc%n==0
    return acc//n

@cache
def full(n,alpha):
    return sum(positive_slots(i,alpha) for i in range(len(alpha),min(sum(alpha),n)+1))

def fast(n,alpha,r):
    assert (2*n)**sum(alpha)<BASE
    total=0
    for j,nu in vertical(alpha):
        for k,mu in vertical(nu):
            c=full(n,mu)
            def hit(t):
                return (c>>((t-k)*SZ))%(1<<SZ) if t>=k else 0
            total+=(-1)**(j+k)*(hit(r)-hit(r-1))
    assert total>=0
    return total

def main():
    count=fail=0
    for a in range(6, 20+1,2):
        for s in range(3,a//2+1):
            for pi in partitions(a+1-2*s,s):
                for B in range(2,min(11,a-s)+1):
                    L=a-B
                    count+=1
                    m=source(a,s,L,pi)
                    if not m:continue
                    n=fast(a+1,(s+L,s)+pi,L+1)
                    if a<=8:
                        assert n==orig(a+1,(s+L,s)+pi,L+1)
                    fail+=m>n
                    print(a,s,B,pi,m,n,flush=True)
        print('checked',a,count,'fail',fail,flush=True)
        char.cache_clear()
    assert count == 3565 and fail == 0

if __name__=="__main__":
    main()
