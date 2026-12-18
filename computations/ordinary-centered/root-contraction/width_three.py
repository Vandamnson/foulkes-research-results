"""Check the all-a target generator using products of binary strings.
Each exterior power is expanded by the cycle formula. Polynomial arithmetic
uses fractions only in the small character expressions, then scales by 5040.
"""
from fractions import Fraction as Q
from collections import defaultdict
from math import factorial, lcm, prod, comb
from functools import cache
from cluster import parts

# weighted strings (k,d) represent z^(k(a+d)) times (1-x^(k(a+d+1)))/(1-x^k)
class Char(dict):
    def __add__(self,b):
        v=Char(self)
        for t,c in b.items():
            v[t]=v.get(t,0)+c
        return Char((t,c) for t,c in v.items() if c)
    def __sub__(self,b):
        return self + Char((t,-c) for t,c in b.items())
    def __mul__(self,b):
        v=defaultdict(int)
        for t,c in self.items():
            for u,d in b.items():
                v[tuple(sorted(t+u))]+=c*d
        return Char((t,c) for t,c in v.items() if c)


def ext(d,r=1):
    v=Char()
    for rho in parts(r):
        den=prod(k**rho.count(k)*factorial(rho.count(k)) for k in set(rho))
        v[tuple(sorted((k,d) for k in rho))]=Q((-1)**(r-len(rho)),den)
    return v


V,W,X,Y=(ext(i) for i in range(-3,1))
H=Char({((0,1),):1}) # constant U1, handled as shifts
W2,W3,W4=(ext(-2,i) for i in range(2,5))
S21=W*W2-W3
S211=W*W3-W4
S22=W2*W2-W*W3
S221=W3*W2-W4*W
F31=X*W*W+V*S211
F22=X*W2+V*S22
F32=Y*W2+X*X*W+V*X*W*W2+ext(-3,2)*S221
P1=F31-H*W*W2
P2=F32-H*(F31+F22)+H*H*S21+W3-Y*W2


def prepare(expr,ell):
    out=defaultdict(int)
    for terms,factor in expr.items():
        assert (factor*5040).denominator==1
        const=sum(k==0 for k,d in terms)
        v=[(k,d) for k,d in terms if k]
        weights=tuple(k for k,d in v)
        slope=sum(weights)-1
        bias=sum(k*d for k,d in v)+const+ell
        assert slope%2==bias%2==0
        assert 1<=len(v)<=7 and all(60%k==0 for k in weights)
        for mask in range(1<<len(v)):
            chosen=[item for i,item in enumerate(v) if mask>>i&1]
            a=slope//2-sum(k for k,d in chosen)
            b=bias//2-sum(k*(d+1) for k,d in chosen)
            for u in range(const+1):
                for j in (0,1):
                    key=(weights,a,b-u-j)
                    out[key]+=int(factor*5040)*comb(const,u)*(-1)**(len(chosen)+j)
    return [(w,s,b,c) for (w,s,b),c in out.items() if c]


@cache
def denom(weights):
    # lazily extended below
    return [1]


def count(weights,index):
    if index<0:return 0
    if not weights:return int(index==0)
    row=denom(weights)
    k=weights[-1]
    while len(row)<=index:
        i=len(row)
        row.append(count(weights[:-1],i)+(row[i-k] if i>=k else 0))
    return row[index]


def multiplicity(table,a):
    t=sum(c*count(w,s*a+b) for w,s,b,c in table)
    assert t%5040==0
    return t//5040


def audit(ell,expr):
    table=prepare(expr,ell)
    first=5
    while any((s>0 and s*first+b<0) or (s<0 and s*first+b>=0) for w,s,b,c in table):
        first+=1
    print('requested weight a minus',ell,'summands',len(table),'threshold',first)
    vals={a:multiplicity(table,a) for a in range(4,first+60*8)}
    print('a=4..12',list(vals.values())[:9])
    print('minimum for a>=5 in sample',min(v for a,v in vals.items() if a>=5))
    low=[]
    for start in range(first,first+60):
        row=[vals[start+60*j] for j in range(8)]
        diff=[]
        while row:
            diff.append(row[0])
            row=[b-a for a,b in zip(row,row[1:])]
        low.append(diff)
    print('minimum forward differences',list(map(min,zip(*low))))
    assert all(row[-1]==0 for row in low)
    assert all(min(row)>=0 and row[0]>0 for row in low)
    assert all(vals[a]>0 for a in range(5,first))
    return vals


if __name__=='__main__':
    for ell,expr in [(1,P1),(2,P2),(0,P2)]:
        audit(ell,expr)
