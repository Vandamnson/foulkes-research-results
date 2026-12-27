"""Test the full source determinant by exact first derivatives and interpolation."""
from itertools import combinations_with_replacement,product
from math import prod
from random import Random
from fractions import Fraction
assert __debug__


class Jet:
    def __init__(self,x,y=0): self.x,self.y=x,y
    def __add__(a,b): return Jet(a.x+b.x,a.y+b.y)
    def __sub__(a,b): return Jet(a.x-b.x,a.y-b.y)
    def __mul__(a,b): return Jet(a.x*b.x,a.y*b.x+a.x*b.y)


def determinant(rows):
    dp={0:Jet(1)}
    for row in rows:
        nxt={}
        for mask,x in dp.items():
            for i,y in enumerate(row):
                if mask>>i&1: continue
                z=mask+(1<<i)
                t=x*y
                v=nxt.get(z,Jet(0))
                nxt[z]=v-t if (mask>>i).bit_count()%2 else v+t
        dp=nxt
    return dp[(1<<len(rows))-1]


def order(values):
    # Sum the Lagrange polynomials on 0,1,... to find the order at zero.
    out=[Fraction(0)]*len(values)
    for i,z in enumerate(values):
        term=[Fraction(z)]
        for j in range(len(values)):
            if i==j: continue
            term=[(x-j*y)/(i-j) for x,y in zip([0]+term,term+[0])]
        out=[x+y for x,y in zip(out,term)]
    return next(i for i,z in enumerate(out) if z)


def test(g,p,r,rng):
    k=g+p
    args=range(k+1)
    neg=range(r)
    values={(P,N):rng.randint(-15,15) for t in range(3)
            for P in combinations_with_replacement(args,t+1)
            for N in combinations_with_replacement(neg,t)}
    pairs=list(combinations_with_replacement(neg,2))[:p]
    assert g<=r and len(pairs)==p
    def evaluate(op=None,i=0,j=0):
        def br(P,N=()):
            u,v=list(P),list(N)
            x=values[tuple(sorted(u)),tuple(sorted(v))]
            if op=='contract':
                z=u.count(i)*v.count(j)
                if z: u.remove(i); v.remove(j)
            elif op=='raise':
                z=u.count(j)
                if z: u.remove(j); u.append(i)
            else: z=0
            return Jet(x,z*values[tuple(sorted(u)),tuple(sorted(v))])
        G=br([0])
        B=lambda t:br([0,0],[t])
        R=lambda y,t:br([0,y],[t])
        rows=[]
        for y in args:
            line=[br([y])]
            for x in range(g):
                line.append(G*br([y,1],[x])-br([1])*R(y,x))
            for x,t in pairs:
                line.append(G*br([0,0,y],[x,t])-B(x)*R(y,t)-B(t)*R(y,x))
            rows.append(line)
        return determinant(rows)
    assert evaluate().x
    for i,j in product(args,neg): assert evaluate('contract',i,j).y==0
    for j in range(1,k+1):
        for i in range(j): assert evaluate('raise',i,j).y==0
    samples=[]
    for t in range(k+2):
        values[(0,),()]=t
        samples.append(evaluate().x)
    a=order(samples)
    assert a>=max(0,k-r)
    return a


if __name__=="__main__":
    rng=Random(203581)
    for g,p,r in ((1,2,2),(2,2,2),(2,3,3),(3,4,4),(3,3,3)):
        orders=[test(g,p,r,rng) for _ in range(3)]
        print("g p length",g,p,r,"guaranteed power",max(0,g+p-r),
              "observed powers",orders,"all contractions and raisings zero")
