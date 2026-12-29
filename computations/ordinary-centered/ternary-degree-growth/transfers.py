"""Check donor ordering, commutation, and determinant compression."""
from math import comb
from itertools import product

strict=equal=0
for D in range(2,100):
    for s in range(1,D):
        for q in range(s+4):
            z=D-1-s
            r=s+3-q
            donors=[D]*z+[D+1]*r+[D+2]*q
            assert len(donors)==D+2
            margins=[d-i for i,d in enumerate(donors)]
            if q:
                assert min(margins)>0
                strict+=1
            else:
                assert min(margins[:-1])>0 and margins[-1]==0
                # A set of s+4 singletons suffices to vary the last two.
                assert (s+4)-2 >= r-1
                assert D+1>z
                equal+=1
print('Donor orders',strict,'strict,',equal,'with one final equality')

# Matrices of exponents, one tuple per slot. E_ij moves a letter j to i.
def act(poly,i,j):
    out={}
    for mon,c in poly.items():
        for pos,m in enumerate(mon[j]):
            if not m:
                continue
            w=[list(t) for t in mon]
            w[j][pos]-=1
            w[i][pos]+=1
            w=tuple(map(tuple,w))
            out[w]=out.get(w,0)+c*m
    return {k:v for k,v in out.items() if v}

def diff(p,q):
    return {k:p.get(k,0)-q.get(k,0) for k in set(p)|set(q) if p.get(k,0)!=q.get(k,0)}

ng=0
for alpha in product(range(3),repeat=6):
    g={tuple(zip(alpha[::2],alpha[1::2])):1}
    assert diff(act(act(g,0,2),1,0),act(act(g,1,0),0,2))==act(g,1,2)
    assert act(act(g,0,2),0,1)==act(act(g,0,1),0,2)
    ng+=1
print('Commutator monomials',ng)

def comps(n,m):
    if m==1:
        yield (n,)
    else:
        for i in range(n+1):
            for b in comps(n-i,m-1):
                yield (i,)+b

nvec=0
for l in range(2,8):
    for m in range(10):
        t=(m,)+(0,)*(l-1)
        trace=dim=0
        for a in comps(m+1,l):
            diag=act({(t,a):1},0,1).get((a,t),0)
            trace+=diag
            dim+=1
        assert dim==comb(m+l,l-1)
        assert trace==m+l and trace<=dim
        nvec+=dim
print('Compression trace terms',nvec)
print('Boundary with one determinant slot fails at m=1:',2>comb(2,0))
