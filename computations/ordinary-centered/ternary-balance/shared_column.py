"""Expand the signed determinants and check common-column substitution."""
from collections import Counter
from itertools import product, permutations
from math import factorial,prod
from random import Random


def sign(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def raw(edges,orders):
    total=0
    for terms in product(permutations(range(3)),repeat=len(edges)):
        counts=Counter((v,d) for edge,p in zip(edges,terms) for v,d in zip(edge,p))
        if all(tuple(counts[v,d] for d in range(3))==row for v,row in enumerate(orders)):
            total+=prod(sign(p) for p in terms)
    return total


heavy=(1,1,2)
light=(1,1,0)
u=raw([(0,1,2)]*2+[(0,1,3)]*2,[heavy,heavy,light,light])
pair=raw([(0,1,2)]*2,[(0,0,2),light,light])
assert (u,pair)==(16,-2)
print("base and pair signed coefficients",u,pair)
for n in range(1,8):
    # Every specific p,q pair leaves a contribution of pair*C_z^2.
    # Keep every term up to degree two at each anchor.
    coeff=Counter({(0,)*n:1})
    for _ in range(2*n):
        step=Counter()
        for v,m in coeff.items():
            for i in range(n):
                if v[i]<2:
                    a=list(v)
                    a[i]+=1
                    step[tuple(a)]+=m
        coeff=step
    assert len(coeff)==1
    assert coeff[(2,)*n]==factorial(2*n)//2**n
    print("n",n,"full coefficient",(u*pair)**n*coeff[(2,)*n])


def det(*cols):
    return sum(sign(p)*prod(col[j] for col,j in zip(cols,p))
               for p in permutations(range(len(cols))))


def plus(a,b):
    return tuple(i+j for i,j in zip(a,b))


gen=Random(4495)
def vector(k):
    return tuple(gen.randint(-4,4) for _ in range(k))


for _ in range(500):
    w,x,y=vector(4),vector(4),vector(4)
    a,b,c,d=vector(3),vector(3),vector(3),vector(3)
    z=plus(a,b)
    assert det(w,x,y,(0,*z))==(
        w[0]*det(z,x[1:],y[1:])-x[0]*det(z,w[1:],y[1:])+y[0]*det(z,w[1:],x[1:]))
    p,q,r,s=vector(3),vector(3),vector(3),vector(3)
    for anchor in (a,b,z,c,d):
        assert (det(anchor,p,q)*det(anchor,r,s)-
                det(anchor,p,r)*det(anchor,q,s)+det(anchor,p,s)*det(anchor,q,r))==0
print("common-column expansion checks",500)
print("induced binary bracket identities",2500)
