"""Test both choices of the donor sets and the determinant lift."""
from itertools import permutations
from collections import Counter
from math import factorial,prod
from random import Random
assert __debug__

def pattern(d,same):
    if same:
        I=tuple(range(d+1))
        j,k,l,h=range(d+1,d+5)
        A=B=I
        blocks=(((0,1),(j,k)),((0,1),(l,h)))
        tail=(l,h)
        C=I[3:]+tail+(k,)
    else:
        I=tuple(range(d))
        x,y,j,k,l=range(d,d+5)
        A=I+(x,)
        B=I+(y,)
        blocks=(((0,1),(k,l)),((1,2),(j,x)))
        tail=(y,l)
        C=I[2:]+tail+(k,)
    S=A,B,C
    a=d+5
    assert all(len(set(T))==len(T)==d+1 for T in S)
    assert j not in set(A+B+C) and k not in set(A+B)
    assert all(d-(i in A)-(i in B)>r for r,i in enumerate(C[:-1]))
    assert len(C[:-1])==d
    misses={(z,i) for z in range(3) for i in range(a) if i not in S[z]}
    for rows,cols in blocks:
        for z in rows:
            for i in cols:
                misses.remove((z,i))
    assert len(misses)==4
    factors=[block for block in blocks for _ in range(2)]
    factors.extend(((r,),(i,)) for r,i in sorted(misses))
    D=[]
    for rows,cols in factors:
        p=list(range(a))
        for z,i in zip(rows,cols):p[i]=a+z
        D.append(tuple(p))
    assert len(D)==8
    for i in range(a+3):
        out=(d-sum(i in T for T in S) if i<a else d+1)
        assert out+sum(i in p for p in D)==a
    return S,D

def mul(A,B):
    out=Counter()
    for x,c in A.items():
        for y,v in B.items():
            if not x&y:out[x|y]+=c*v
    return {k:v for k,v in out.items() if v}

def sign(L):
    return (-1)**sum(x>y for i,x in enumerate(L) for y in L[i+1:])

def det(p):
    # Old columns are the identity, new ones have independent entries.
    a=len(p)
    ans=Counter()
    miss=set(range(a))-set(p)
    for order in permutations(sorted(miss)):
        M=list(p)
        mask=0
        k=0
        for i,x in enumerate(p):
            if x>=a:
                M[i]=order[k]
                mask|=1<<((x-a)*a+order[k])
                k+=1
        ans[mask]+=sign(M)
    return ans

def check(d,same,rng):
    a=d+5
    S,D=pattern(d,same)
    A=[[rng.choice((-3,-2,-1,1,2,3)) for i in range(a)] for j in range(a)]
    old=tuple(range(a))
    powers=[d-sum(i in T for T in S) for i in old]
    c=prod(factorial(d)//factorial(r) for r in powers)
    total=0
    for rep in range(12):
        p=tuple(rng.sample(old,a))
        q=tuple(rng.sample(range(a,a+3),3))
        perm=p+q
        coefficient={0:1}
        for cols in D:
            coefficient=mul(coefficient,det(tuple(perm[i] for i in cols)))
        mask=sum(1<<((q[z]-a)*a+p[i]) for z in range(3) for i in old if i not in S[z])
        assert coefficient=={mask:4}
        # Expand the receiver powers directly, reducing mod P_zi^2.
        for z,T in enumerate(S):
            for i in T:
                coefficient=mul(coefficient,{1<<((q[z]-a)*a+j):A[i][j] for j in old})
        scale=c*prod(A[i][p[i]]**powers[i] for i in old)
        lhs=coefficient.get((1<<(3*a))-1,0)*scale
        # Adjoint by independent assignments of the labels.
        rhs=scale*prod(sum(prod(A[i][p[j]] for i,j in zip(T,L))
                           for L in permutations(T)) for T in S)
        assert lhs==4*rhs
        total+=abs(rhs)
    assert total>0
    print('degree',d,'equal first sets',same,'placements 12','absolute sum',total)

if __name__=='__main__':
    for d in range(2,61):
        for same in (False,True):
            pattern(d,same)
    print('degree and strict order checks, d = 2 through 60, both patterns')
    rng=Random(827)
    for d in range(2,6):
        for same in (False,True):
            check(d,same,rng)
