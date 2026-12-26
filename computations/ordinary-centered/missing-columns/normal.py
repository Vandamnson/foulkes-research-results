"""Check the bottom-degree obstruction for polynomial kernel vectors."""
from itertools import combinations_with_replacement,product
from sympy import Matrix
assert __debug__


def obstruction(p,r,h,k):
    # The top block is (I_r 0). After eliminating the first r coordinates,
    # the lower l-vector must annihilate n independent variable columns.
    l,n=p-r,h-r
    assert 0<n<l
    xs=list(combinations_with_replacement(range(l*n),k))
    entries={}
    rows={}
    for j,(i,x) in enumerate(product(range(l),xs)):
        for a in range(n):
            t=a,tuple(sorted(x+(i*n+a,)))
            u=rows.setdefault(t,len(rows))
            entries[u,j]=1
    count=l*len(xs)
    # Sparse exact column elimination.
    from fractions import Fraction
    cols=[{} for _ in range(count)]
    for (u,j),v in entries.items(): cols[j][u]=v
    pivots={}
    for v in cols:
        while v:
            a=min(v)
            if a not in pivots:
                pivots[a]={i:Fraction(x,v[a]) for i,x in v.items()}
                break
            c=v[a]
            for i,x in pivots[a].items():
                v[i]=v.get(i,0)-c*x
                if not v[i]: del v[i]
    nullity=count-len(pivots)
    if k<n:
        assert nullity==0
    else:
        from math import comb
        assert nullity==comb(l,n+1)
    return nullity


def minor(p,r,h):
    # A sharp vector of signed cofactors on the first h+1 rows.
    from sympy import symbols,Poly
    t=symbols('t')
    A=Matrix(p,h,lambda i,j:(j+2)**i*(1 if i<r else t))
    top=A[:h+1,:]
    R=Matrix([(-1)**i*top[[j for j in range(h+1) if j!=i],:].det(method='domain-ge')
              for i in range(h+1)])
    assert all(f.expand()==0 for f in R.T*top)
    order=min(i for a in R if a for i, in Poly(a,t).monoms())
    assert order==h-r


if __name__=="__main__":
    for p,r in ((5,2),(6,2),(7,3),(7,2)):
        for h in range(r+1,p-r+1):
            dims=[obstruction(p,r,h,k) for k in range(h-r+1)]
            minor(p,r,h)
            print("p r h",p,r,h,"kernel dimensions through degree h-r",dims)
