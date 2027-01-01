"""Exact small-character checks for the centered complement and the sign test."""
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod
from collections import Counter
from functools import lru_cache

def determinant(mat):
    mat = [list(row) for row in mat]
    n = len(mat)
    div = sign = 1
    for k in range(n-1):
        if not mat[k][k]:
            pivot = next((i for i in range(k+1,n) if mat[i][k]),None)
            if pivot is None:
                return 0
            mat[pivot], mat[k] = mat[k], mat[pivot]
            sign *= -1
        for i in range(k+1,n):
            for j in range(k+1,n):
                x = mat[i][j]*mat[k][k]-mat[k][j]*mat[i][k]
                assert x % div == 0
                mat[i][j] = x//div
        div = mat[k][k]
    return sign*mat[-1][-1]


@lru_cache(None)
def schur(lam, cycles, centered=False):
    n = len(lam)
    if not n:
        return 1
    h = [1]+[0]*(lam[0]+n)
    for c in cycles:
        for j in range(c,len(h)):
            h[j] += h[j-c]
    if centered:
        h = [v-w for v,w in zip(h,[0]+h)]
    return determinant([[h[k+j-i] if k+j>=i else 0 for j in range(n)]
                        for i,k in enumerate(lam)])


@lru_cache(None)
def classes(n):
    out = Counter()
    for pi in permutations(range(n)):
        seen = set()
        parts = []
        for i in range(n):
            if i in seen:
                continue
            j = i
            count = 0
            while j not in seen:
                seen.add(j)
                count += 1
                j = pi[j]
            parts.append(count)
        out[tuple(sorted(parts))] += 1
    return out


def complements():
    total = odd = 0
    for N in range(3,8):
        for q in range(1,6):
            for w in combinations_with_replacement(range(q+1),N-2):
                nu = (q,)+w[::-1]
                omega = tuple(q-i for i in reversed(nu))
                for cycles in classes(N):
                    sign = (-1)**((N-len(cycles))*q)
                    a = schur(nu,cycles,True)
                    b = schur(nu,cycles+(1,),True)
                    assert a == sign*schur(omega,cycles,True)
                    assert b == sign*schur((q,)+omega,cycles+(1,),True)
                    total += 1
                    odd += int(sign==-1 and (a or b)!=0)
    print("centered comparisons",total,"nonzero negative-sign twists",odd)

def projections():
    count = 0
    for blocks in ((2,), (3,), (4,), (2,2),(3,2),(3,3),(2,2,2)):
        D = max(blocks)
        order = prod(factorial(d) for d in blocks)
        for j in range(len(blocks),len(blocks)+2):
            n = sum(blocks)+j
            for q in (D*D+2,2*D*D+1,3*D*D+4):
                for below in (0,1,q-D*D):
                    alpha = (q,)*j+(below,)*(n-j)
                    gamma = (q-D*D,)*j+(below,)*(n-j)
                    dimension = schur(gamma,(1,)*n)
                    assert dimension>0
                    for signs in product((1,-1),repeat=len(blocks)):
                        numerator = 0
                        for cs in product(*(classes(d) for d in blocks)):
                            cycles = sum(cs,())+(1,)*j
                            cf = prod(classes(d)[u]*s**(d-len(u))
                                      for u,d,s in zip(cs,blocks,signs))
                            numerator += cf*schur(alpha,tuple(sorted(cycles)))
                        assert numerator%order==0 and numerator>=dimension
                        count += 1
    print("projection tests before dimension estimates",count)


if __name__=="__main__":
    complements()
    projections()
