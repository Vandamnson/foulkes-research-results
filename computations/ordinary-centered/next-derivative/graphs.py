"""Check all four-vertex multigraph reductions and the new cutoff inequalities."""
from itertools import combinations
from math import comb

edges=list(combinations(range(4),2))
def edge(i,j):return edges.index(tuple(sorted((i,j))))

def counts(d,m):
    if m==1:
        yield (d,)
    else:
        for a in range(d+1):
            for v in counts(d-a,m-1):yield (a,)+v

def graph(N,C):
    # A vanishing test on all assignments of edge directions propagates
    # from two replacement graphs to the original by e_ij = e_ik + e_kj.
    missing=set()
    total=0
    for g in counts(C,6):
        total+=1
        degrees=[g[0]+g[1]+g[2],g[0]+g[3]+g[4],g[1]+g[3]+g[5],g[2]+g[4]+g[5]]
        if min(degrees) and max(degrees)>=N:missing.add(g)
    assert total==comb(C+5,5)
    start=len(missing)
    def replace(g,t,s):
        a=list(g)
        a[t]-=1
        a[s]+=1
        return tuple(a)
    def forced(g):
        for t,(i,j) in enumerate(edges):
            if not g[t]:continue
            for k in range(4):
                if k in (i,j):continue
                if replace(g,t,edge(i,k)) not in missing and replace(g,t,edge(k,j)) not in missing:
                    return True
        return False
    steps=0
    while missing:
        hit={g for g in missing if forced(g)}
        assert hit,(N,C,next(iter(missing)))
        missing-=hit
        steps+=1
    return total,start,steps

def cutoff(a,j):
    p=a+j
    L=3*a-1
    N=a+1 if j==0 else a+1-(j+1)//2
    E=L-p-N
    assert N>=6 and p>=9 and 0<=E<=N-2
    assert 2*(N+E-p+6)<=3*N-2
    assert E<=(p-2 if j==0 else p-3 if j==1 else p-5)
    for k in (2,3,4):
        r=p-k
        assert r+E<N+r-1
        if k==4:assert L-r-1<=2*N+1
        if k==3:assert L-r-2<=2*N-1
        if k==2:assert L-2*r+2==N+E-p+6
    # The slack increases by one for each larger b.
    assert 4*(N-1)-2*(N+1)>=N

if __name__=='__main__':
    print('N C graphs requiring-reduction rounds')
    for N in range(6,23):
        for C in (N,N+1):print(N,C,*graph(N,C),flush=True)
    num=0
    for a in range(9,1001):
        for j in range(a-1):
            cutoff(a,j)
            num+=1
    print('cutoffs checked a=9..1000',num)
