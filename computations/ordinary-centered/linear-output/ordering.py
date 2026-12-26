"""Reverse hits, accounting for all losses at labeled positions."""
from itertools import combinations,combinations_with_replacement
from math import comb


def check():
    count = survive = 0
    for higher in combinations_with_replacement(range(2,6),5):
        for e in range(5):
            L=sum(d-1 for d in higher)
            positions=(0,)*min(5,L)+(1,)*e+higher
            for i,d in enumerate(positions):
                if not d: continue
                for lost in combinations([j for j in range(len(positions)) if j!=i],d):
                    parent=sorted(x+(j in lost) for j,x in enumerate(positions) if j!=i)
                    G=tuple(x for x in parent if x>=2)
                    u=sum(positions[j]==1 for j in lost)
                    assert len(G)==5-(d>=2)+u
                    count+=1
                    if len(G)<5 or len(G)==5 and G[::-1]>higher[::-1]: continue
                    survive+=1
                    if d==1: assert positions[lost[0]]<=1
                    else:
                        assert u>=1
                        if u==1: assert max(positions[j] for j in lost)<d
    print(count,"loss patterns",survive,"survive ordering")


def thresholds():
    tests = 0
    for m in range(21):
        for K in range(1,14):
            for delta in range(5):
                for H in range(7):
                    C = comb(m+K,m+1)
                    T = max(5,m*m-delta)
                    b = C+H+K*(T-1)+m+delta+1
                    b += b%2
                    lower = (b-m-delta-C-H+K-1)//K
                    assert lower>=T
                    assert m-1+delta+lower>=m*m+m-1
                    assert m-1+delta+lower>=m+2
                    tests+=1
    print(tests,"threshold tests")
    for K in range(4,4002,2):
        v=K*K
        b=4*K*v+2
        a=b-1
        rows=[(b+K,6*v),(b,3*K*v-6*v),(b-2,K*v),(2,1)]
        assert all(d%2==0 and n>0 for d,n in rows)
        assert sum(n for d,n in rows)==a and sum(d*n for d,n in rows)==a*b
        assert comb(K+2,3)+4*K<b-4
        assert 4*sum(n for d,n in rows if d>=b)==3*(a-1)
    print("family for even K=4..4000")


if __name__=="__main__":
    check()
    thresholds()
