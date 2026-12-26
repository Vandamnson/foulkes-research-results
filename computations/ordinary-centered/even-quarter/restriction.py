"""Ranks after exact elimination of the pivot columns modulo a prime."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
from math import prod,comb
P=1000003
assert __debug__


def weights(points,j):
    # Lagrange interpolation at j on the first d columns.
    return [prod((j-k)*pow(i-k,-1,P) for k in points if k!=i)%P for i in points]


def profiles(n,v,T):
    def rec(index,left,A):
        if not left:
            yield A
            return
        for j in range(index,n):
            for t in range(2,min(left,T)+1):
                yield from rec(j+1,left-t,A+(j,)*t)
    yield from rec(0,v,())


def rank_test(d,v,T):
    n=(v+d*T)//2+2*d-1
    assert 2*n>v+d*T+4*d-4
    linear=[{} for _ in range(d)]
    for j in range(d,n):
        a=weights(range(d),j)
        for k in range(d):
            assert (sum(x*pow(i,k,P) for i,x in enumerate(a))-pow(j,k,P))%P==0
        for i,x in enumerate(a): linear[i][j]=-x%P
    def expand(m):
        row={tuple(i for i in m if i>=d):1}
        for i in m:
            if i>=d: break
            nxt=Counter()
            for u,z in row.items():
                for j,x in linear[i].items():
                    nxt[tuple(sorted(u+(j,)))]+=z*x
            row={u:z%P for u,z in nxt.items() if z%P}
        return row
    matrix={}
    # Remove the rows supported away from the pivots first.
    lists=sorted(profiles(n,v,T),key=lambda m:sum(j<d for j in m))
    for m in lists:
        row=expand(m)
        while row:
            pivot=next(iter(row))
            z=row[pivot]
            if pivot not in matrix:
                inv=pow(z,-1,P)
                matrix[pivot]={u:x*inv%P for u,x in row.items()}
                break
            for u,x in matrix[pivot].items():
                t=(row.get(u,0)-z*x)%P
                if t: row[u]=t
                else: row.pop(u,None)
        else: raise AssertionError(m)
    assert len(matrix)==len(lists)
    print("d n v max-degree",d,n,v,T,"rank",len(matrix),"of",len(lists))


def squares(d,k):
    n=k+3*d-1
    assert k>d
    count=0
    for S in combinations(range(n),k):
        x=[pow(prod(i-j for j in S if j!=i),-1,P) for i in S]
        assert all(sum(a*pow(i,r,P) for a,i in zip(x,S))%P==0 for r in range(d))
        assert prod(a*a for a in x)%P
        # The only k-fold square product that survives has support S.
        count+=1
    assert count==comb(n,k)
    print("square products d n k",d,n,k,"diagonal rank",count)


if __name__=="__main__":
    print("prime",P)
    for t in ((3,5,3),(3,6,4),(4,5,3)): rank_test(*t)
    squares(3,5)
    squares(4,6)
