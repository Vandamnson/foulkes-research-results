"""Test the comparison to the Koszul complex with actual Young symmetrizers."""
from itertools import permutations, product
from collections import Counter
from functools import cache
from math import comb
from descent import K, insert, plus, anti, P, ordinary

@cache
def young(m,l):
    # Row symmetrizer followed by column antisymmetrizer.
    A=Counter()
    for X in product(range(2),repeat=l):
        row=list(range(m+l))
        for i,v in enumerate(X):
            if v:row[i],row[i+m]=row[i+m],row[i]
        for a in permutations(range(m)):
            for b in permutations(range(m,m+l)):
                col=a+b
                A[tuple(col[i] for i in row)]+=anti(col)[1]
    return {pi:z for pi,z in A.items() if z}

def top(m,l,R):
    out=Counter()
    for pi,z in young(m,l).items():
        M=[0]*len(pi)
        for i,j in enumerate(pi):M[j]=R[i]
        out[tuple(M)]+=z
    return {r:v%P for r,v in out.items() if v%P}

@cache
def singleton(R):
    a={}
    for X in product(range(2),repeat=len(R)):
        J,z=anti(tuple(r+x for r,x in zip(R,X)))
        if z:a[J,X]=z
    return a

def apply(V):
    out={}
    for R,v in V.items():
        plus(out,v,singleton(R))
    return out

def test(m,l,h):
    p=m+l
    nu=(2,)*l+(1,)*(m-l)
    syz=m-l+1
    V={}
    image={}
    for R in product(range(h),repeat=p):
        X=top(m,l,R)
        if insert(V,X.copy()):insert(image,apply(X))
    assert len(image)==syz*comb(h+1,p)
    print(m,l,h,len(V),len(image),len(V)-len(image))
    if p>4 or h>4:return
    L={}
    for cols in K(p,h,p).values():
        for Z in cols:
            Y={}
            for (A,R,I),v in Z.items():
                if len(A)==p:plus(Y,v,top(m,l,R))
            assert not apply(Y)
            insert(L,Y)
    assert len(L)+len(image)==len(V)
    # In degree p+1 the first Koszul cycles have one pure factor.
    W={}
    for cols in K(p+1,h,p).values():
        for Z in cols:
            Y={}
            for (A,R,I),v in Z.items():
                if len(A)<p:continue
                for (J,X),b in apply(top(m,l,R)).items():
                    key=I,J,X
                    Y[key]=(Y.get(key,0)+v*b)%P
            Y={i:v for i,v in Y.items() if v}
            D=Counter()
            for (I,J,X),y in Y.items():
                for i,t in enumerate(J):
                    D[tuple(sorted(I+(t,))),J[:i]+J[i+1:],X]+=(-1)**i*y
            assert all(z%P==0 for z in D.values())
            insert(W,Y)
    assert len(W)==syz*comb(h+1,p+1)
    print("  lifted kernel",len(L),"next cycles",len(W),
          "next space",sum(ordinary(p+1,h,nu)))

if __name__=='__main__':
    print("modulus",P)
    print("column-heights degree singleton-space theta-rank kernel")
    for m,l in [(1,1),(2,1),(2,2),(3,1),(3,2)]:
        for h in range(2,6):
            test(m,l,h)
