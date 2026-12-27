"""Simultaneous highest space and restriction rank in two small alphabets."""
from collections import defaultdict, Counter
from itertools import product, combinations
from fractions import Fraction
assert __debug__


def rank(columns):
    basis={}
    for col in columns:
        c={k:Fraction(a) for k,a in col.items() if a}
        while c:
            i=min(c)
            if i not in basis:
                basis[i]=c
                break
            v=basis[i]
            u=c[i]/v[i]
            for j,a in v.items():
                c[j]=c.get(j,0)-u*a
                if not c[j]: del c[j]
    return len(basis)


def out(site,kind):
    # Derivatives in A = wedge(U x V), B = wedge(Sym^2 V).
    # A letter is recorded by its two second-coordinate indices.
    # B is recorded by the exponent of its second coordinate.
    w,x,A,B=site
    if kind==0 and w: yield w,(w-1,x,A,B)
    if kind==1 and x: yield x,(w,x-1,A,B)
    for i,pair in enumerate(A):
        if not pair[kind]: continue
        pair=(0,pair[1]) if not kind else (pair[0],0)
        if pair in A: continue
        row=sorted(A[:i]+A[i+1:]+(pair,))
        yield (-1)**abs(row.index(pair)-i),(w,x,tuple(row),B)
    if kind:
        for i,t in enumerate(B):
            if not t or t-1 in B: continue
            yield t,(w,x,A,B[:i]+(t-1,)+B[i+1:])


def check(n,m,h,l):
    spaces=defaultdict(list)
    for w,x,A,B in product(range(n+1),range(m+1),
                           combinations(product(range(2),repeat=2),h),
                           combinations(range(3),l)):
        a=w+sum(i for i,j in A)
        b=x+sum(j for i,j in A)+sum(B)
        if 2*a<=n+h and 2*b<=m+h+2*l:
            spaces[a,b].append((w,x,A,B))
    count=0
    for slots in spaces.values():
        cols=[]
        for v in slots:
            col=Counter()
            for k in range(2):
                for a,w in out(v,k): col[k,w]+=a
            cols.append(col)
        count+=len(slots)-rank(cols)
        # The only components retained by evaluation are w=x=0.
        for v,col in zip(slots,cols):
            if v[:2]==(0,0): col[2,v]=1
        assert rank(cols)==len(slots)
    return len(spaces),count


if __name__=='__main__':
    res=[check(*key) for key in product(range(5),range(5),range(5),range(4))]
    print("tensor products",len(res),"dominant weights",sum(a for a,b in res),
          "total highest dimension",sum(b for a,b in res))
