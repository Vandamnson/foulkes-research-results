"""Test the lift bound for a single excess row and deficit row via (26)."""
from collections import defaultdict
from itertools import permutations
from functools import cache
from small import sign, compositions, partitions

# Rank d+1. Coordinates 0 through d-2 and coordinate d suffice, since
# total positive degree before multiplication by E is fixed by n and excess.
@cache
def table(d,n,C):
    base=n*d+C+2*d+5
    def key(u):
        return sum(base**i*z for i,z in enumerate(u[:-2]+u[-1:]))
    M=[[defaultdict(int) for _ in range(C+1)] for _ in range(n+1)]
    M[0][0][0]=1
    # Begin with the rarer excess-positive letters. Last coordinate cannot
    # exceed C+d during Weyl extraction, even after denominator shifts.
    for e in range(C,-1,-1):
        for u in sorted(compositions(d+e,d+1),key=lambda v:-v[-1]):
            delta=key(u)
            for j in range(1,n+1):
                if e and e*j>C:break
                for h in range(e,C+1):
                    new=M[j][h]
                    for k,v in M[j-1][h-e].items():
                        if (k+delta)//base**(d-1)<=C+d:
                            new[k+delta]+=v
    return M,base


def coeff(d,n,C,b,c):
    assert c<=C and b<=n
    A,base=table(d,n,C)
    xi=(b,)*d+(c,)
    answer=0
    for perm in permutations(range(d+1)):
        wt=[x+t-i for i,(x,t) in enumerate(zip(xi,perm))]
        for mask in range(1<<(d+1)):
            beta=[x-((mask>>i)&1) for i,x in enumerate(wt)]
            h=c-mask.bit_count()
            if min(beta)<0 or h<0:continue
            key=sum(base**i*x for i,x in enumerate(beta[:-2]+beta[-1:]))
            answer+=sign(perm)*(-1)**(c-h)*A[b][h].get(key,0)
    return answer


if __name__=='__main__':
    assert __debug__
    print('a b d c | stable source | residual rectangular coefficient | target')
    for d,n,C in [(1,20,6),(2,32,6),(3,36,4)]:
        D=1 if d==1 else d+d%2
        for c in range(2,C+1):
            for b in sorted({2*D*c+2*((max(d,c//2)+1)//2),n}):
                a=b-d
                m=b-2*D*c
                assert b<=n and m>=max(d,c//2) and a>=c
                r=coeff(d,n,C,m,0)
                s=sum(1 for nu in partitions(c,c,c) if min(nu)>=2)
                t=coeff(d,n,C,b,c)
                print(a,b,d,c,'|',s,'|',r,'|',t,flush=True)
                assert r>=1 and t>=s*r
        table.cache_clear()

