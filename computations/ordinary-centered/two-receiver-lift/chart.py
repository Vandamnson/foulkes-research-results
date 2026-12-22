"""Two ways of computing the averaged Taylor coefficient over the integers."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import factorial, prod
from random import Random
assert __debug__

def sign(p):
    return (-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:])

def mul(A,B):
    # Quotient by the squares of all the auxiliary variables.
    out=Counter()
    for i,c in A.items():
        for j,d in B.items():
            if not i&j:
                out[i|j]+=c*d
    return {i:v for i,v in out.items() if v}

@cache
def det(a,p):
    # X=identity. Expand each new column in the standard basis,
    # then take the ordinary determinant, preserving column order.
    missing=set(range(a))-set(p)
    out={}
    for order in permutations(missing):
        w=list(p)
        mask=0
        k=0
        for i,x in enumerate(p):
            if x>=a:
                w[i]=order[k]
                mask|=1<<((x-a)*a+order[k])
                k+=1
        out[mask]=sign(w)
    return out

def check(a,r,rng):
    t=4+a%2
    d=a+2-t
    m=d+1
    A=tuple(range(m))
    B=tuple(range(r,m+r))
    O=tuple(range(a))
    P=[O]*(t-2*(t-3))
    for new,S in [(a,A),(a+1,B)]:
        for i in O:
            if i not in S:
                P.append(O[:i]+(new,)+O[i+1:])
    assert len(P)==t
    mat=[[rng.randrange(-4,6) or 1 for i in O] for j in O]
    # One labeled product of powers. Full averaging takes care of
    # projection onto the required old character on the right.
    powers=[d-(i in A)-(i in B) for i in O]
    c=prod(factorial(d)//factorial(s) for s in powers)
    factors=[(i,i) for i in O for _ in range(powers[i])]
    factors+=[(a,i) for i in A]+[(a+1,i) for i in B]
    def linear(slot,i):
        if slot<a:
            return {0:mat[i][slot]}
        return {1<<((slot-a)*a+j):mat[i][j] for j in O}
    lhs=wrong=0
    for perm in permutations(range(a+2)):
        v={0:c}
        for p in P:
            v=mul(v,det(a,tuple(perm[i] for i in p)))
        for slot,i in factors:
            v=mul(v,linear(perm[slot],i))
            if not v:break
        val=v.get((1<<(2*a))-1,0)
        if max(perm[:a])>=a:
            wrong+=1
            assert not val
        lhs+=val
    # Apply adjoint transfers without the auxiliary variables.
    rhs=0
    for perm in permutations(O):
        def back(S):
            return sum(prod(mat[i][perm[j]] for i,j in zip(S,p))
                       for p in permutations(S))
        rhs+=sign(perm)**t*c*prod(mat[i][perm[i]]**powers[i] for i in O)*back(A)*back(B)
    # Do not divide by b! on the left. Both orders of the receivers survive.
    assert lhs==2*rhs
    print('a',a,'overlap',len(set(A)&set(B)),'permutations',factorial(a+2),
          'mixed zeros',wrong,'coefficient',lhs,flush=True)
    return lhs

if __name__=='__main__':
    rng=Random(862)
    for a in (4,5):
        vals=[check(a,r,rng) for r in range(2+a%2)]
        assert any(vals)
