"""Exact checks of the support-kernel assertion in the new-direction lemma.

Evaluate products of initial minors in ordinary commuting variables.  Use
integer elimination with no modular reduction. N,q here test the lemma on
its own, including ranks far below the hypotheses of the main comparison.
"""
from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from functools import cache
from math import gcd

assert __debug__

def plus(a,b,c=1):
    for m,v in b.items():
        a[m]=a.get(m,0)+c*v
        if not a[m]:del a[m]
    return a

def times(a,b):
    out=Counter()
    for m,x in a.items():
        for n,y in b.items():
            out[tuple(sorted(m+n))]+=x*y
    return {m:v for m,v in out.items() if v}

def reduce_by(B,f):
    f=dict(f)
    while f:
        u=min(f)
        if u not in B:return f
        row=B[u]
        g=gcd(f[u],row[u])
        r,s=f[u]//g,row[u]//g
        f=plus({x:s*y for x,y in f.items()},row,-r)
        if f:
            k=gcd(*f.values())
            if k>1:f={x:y//k for x,y in f.items()}
    return f

def insert(B,f):
    z=reduce_by(B,f)
    if not z:return
    B[min(z)]=z

def multiminors(shape,alphabet):
    """Semistandard products in a chosen ordered list of vectors."""
    heights=tuple(sum(i<=r for r in shape) for i in range(1,shape[0]+1))
    @cache
    def minor(labels):
        f={}
        for perm in permutations(labels):
            sign=(-1)**sum(a>b for a,b in combinations(perm,2))
            term={():sign}
            for i,j in enumerate(perm):
                term=times(term,{((i,k),):v for k,v in alphabet[j].items()})
            plus(f,term)
        return f
    def extend(i,previous,f):
        if i==len(heights):
            yield f
            return
        for choice in combinations(range(len(alphabet)),heights[i]):
            if all(a<=b for a,b in zip(previous,choice)):
                yield from extend(i+1,choice,times(f,minor(choice)))
    yield from extend(0,(),{():1})

def supported(shape,alphabet,bound):
    B={}
    for subset in combinations(alphabet,bound):
        for f in multiminors(shape,subset):
            insert(B,f)
    return B

def substitute(f,n):
    """Map the last basis vector to sum t_i e_i for 0<=i<n."""
    result=defaultdict(dict)
    for mon,a in f.items():
        for labels in product(range(n),repeat=sum(k==n for i,k in mon)):
            coeff=result[tuple(sorted(labels))]
            index=iter(labels)
            out=tuple(sorted((i,next(index) if k==n else k) for i,k in mon))
            plus(coeff,{out:a})
    return result

def residual(B,f):
    """A linear choice of representatives, using rational pivots."""
    from fractions import Fraction
    f=dict(f)
    out={}
    while f:
        p=min(f)
        if p in B:
            plus(f,B[p],-Fraction(f[p],B[p][p]))
        else:
            out[p]=f.pop(p)
    return out

def check(N,nu):
    q=nu[0]
    E=N-q
    n=N-1
    assert E>=1 and len(nu)<=n
    coords=[{i:1} for i in range(n)]+[{i:-1 for i in range(n)}]
    # In W+ the coordinate labels other than the new one are proportional
    # to N*x_j-h. Scaling whole vectors does not affect their spans.
    coords_plus=[{**{k:N*t for k,t in z.items()},n:-1} for z in coords]+[{n:1}]
    B=supported(nu,coords,E-1)
    A=supported(nu,coords_plus,E)
    basis=list(multiminors(nu,[{i:1} for i in range(N)]))
    full={}
    matrix={}
    for f in basis:
        y=substitute(f,n)
        assert max(map(len,y))<=q
        insert(full,{(u,m):a for u,g in y.items() for m,a in g.items()})
        block={(0,u,m):a for u,g in y.items() for m,a in residual(B,g).items()}
        block.update({(1,(),m):a for m,a in residual(A,f).items()})
        from math import lcm
        scale=lcm(*(a.denominator for a in block.values()))
        insert(matrix,{m:int(a*scale) for m,a in block.items()})
    assert len(full)==len(basis)
    # All output columns precede input columns. Pivots only in the first
    # block mean ker(substitution mod B) lies inside A.
    assert all(mark==0 for mark,u,m in matrix)
    print(N,nu,'dim',len(basis),'F_E',len(A),'F_prev',len(B),
          'output-quotient rank',len(matrix),'kernel',len(basis)-len(matrix),flush=True)

if __name__=='__main__':
    for N,nu in [
        (4,(2,)),(4,(2,1)),(4,(2,2)),(4,(2,2,1)),
        (5,(2,1)),(5,(2,2)),(5,(2,2,1)),(5,(3,1)),(5,(3,2)),
        (6,(3,)),(6,(3,1)),(6,(3,2)),(6,(4,1)),
    ]:
        check(N,nu)
