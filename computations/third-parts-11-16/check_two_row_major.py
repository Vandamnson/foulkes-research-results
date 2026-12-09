"""Independent test via ballot words for two-row tableaux and direct subset weights."""
from collections import Counter
from math import comb
from functools import cache

@cache
def weights(n,r):
    # Factors indexed by the weights, without the Gaussian recurrence.
    if not 0<=r<=n:
        return Counter()
    rows=[Counter({0:1})]+[Counter() for _ in range(r)]
    for i in range(n):
        for j in range(min(i+1,r),0,-1):
            for a,c in rows[j-1].items():
                rows[j][a+n-1-2*i]+=c
    return rows[r]

def check(end=22):
    words=shapes=0
    for n in range(2,end+1):
        A=[Counter() for _ in range(n//2+1)]
        def visit(a,b,last,maj):
            if a+b==n:
                A[b][maj]+=1
                return
            visit(a+1,b,0,maj)
            if a>b:
                visit(a,b+1,1,maj+(a+b if last==0 else 0))
        visit(0,0,None,0)
        assert sum(map(lambda c:sum(c.values()),A))==comb(n,n//2)
        for b,T in enumerate(A):
            center=min(T)+max(T)
            expected=Counter({2*j-center:c for j,c in T.items()})
            difference=weights(n-1,b).copy()
            difference.subtract(weights(n-1,b-2))
            assert expected==difference,(n,b)
            for u in range(min(T),max(T)+1):
                if 2*u<=center:
                    assert T[u]>=T[u-2]
                else:
                    assert T[u]>=T[u+2]
            shapes+=1
            words+=sum(T.values())
    print('Two-row partitions through size',end)
    print(shapes,'shapes,',words,'tableaux, all centered identities and parity checks passed')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
