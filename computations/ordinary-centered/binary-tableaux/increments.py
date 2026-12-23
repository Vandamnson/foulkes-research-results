"""Centered multiplicities by the character of the permutation representation."""
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts
assert __debug__


def det(A):
    A = [list(row) for row in A]
    result = prev = 1
    for i in range(len(A)-1):
        j = next((r for r in range(i,len(A)) if A[r][i]),None)
        if j is None:
            return 0
        if j!=i:
            A[i],A[j] = A[j],A[i]
            result *= -1
        d = A[i][i]
        for r in range(i+1,len(A)):
            for j in range(i+1,len(A)):
                q,rem = divmod(A[r][j]*d-A[r][i]*A[i][j],prev)
                assert not rem
                A[r][j] = q
        prev = d
    return result*A[-1][-1]


@cache
def cycles(m):
    from math import factorial
    total = factorial(m)
    out = []
    for mu in parts(m):
        d = 1
        for i in set(mu):
            d *= i**mu.count(i)*factorial(mu.count(i))
        out.append((mu,total//d))
    assert sum(k for _,k in out)==total
    return tuple(out)


@cache
def degree(m,rho):
    if m<=len(rho):
        return 0
    size = rho[0]+len(rho)
    result = 0
    for mu,k in cycles(m):
        H = [1,-1]+[0]*(size-2)
        for e in mu:
            for i in range(e,size):
                H[i] += H[i-e]
        A = [[H[x+j-i] if x+j>=i else 0 for j in range(len(rho))]
             for i,x in enumerate(rho)]
        result += k*det(A)
    answer,r = divmod(result,sum(k for _,k in cycles(m)))
    assert not r and answer>=0
    return answer


def changes(rho,b):
    values = [degree(n,rho) for n in range(len(rho),b+1)]
    assert values==sorted(values)
    return [(len(rho)+i,t-u) for i,(u,t) in enumerate(zip(values,values[1:]),1) if t>u]


def main():
    count = 0
    for d in (2,3,4,5,6):
        for l in range(3,13):
            inc = changes((d,)*l,16)
            if d==2:
                assert inc==[(l+1,1)]
            assert degree(l+1,(d,)*l)==int(d%2==0)
            count += 1
            if l in (5,9,11):
                print("width",d,"height",l,"changes through 16",inc)
    print("rectangular tails",count)


if __name__=="__main__":
    main()
