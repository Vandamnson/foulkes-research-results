"""Exact joint injectivity for a sample of binary examples with two candidate positions.
Uses the full transferred images without projecting to a common type.
"""
from fractions import Fraction as F
from math import comb
from random import Random

def wedge(x,y):
    return x[0]*y[1]-x[1]*y[0]

def evaluate(h, m, i, k, z, y, point):
    # In a,b,c of degrees i,k,deg(c), take [a,b]^m [a,c]^(h-m)
    # times the appropriate product of first coordinates.  Seek
    # [u^z v^y] with a replaced by x+u b+v Y.
    x,b,Y,c,deg_c=point
    total=0
    assert 0<=m<=k and 0<=h-m<=deg_c
    # Expand by v in the first two brackets, then extract u.
    for p in range(min(y,m)+1):
        coeff=comb(m,p)*wedge(x,b)**(m-p)*wedge(Y,b)**p
        for q in range(min(h-m,y-p)+1):
            a=h-m-q
            d=i-h-(y-p-q)
            if d<0:continue
            val=coeff*comb(h-m,q)*wedge(Y,c)**q * comb(i-h,y-p-q)*Y[0]**(y-p-q)
            for u in range(max(0,z-d), min(z,a)+1):
                bcoeff=comb(a,u)*wedge(x,c)**(a-u)*wedge(b,c)**u
                mono=comb(d,z-u)*x[0]**(d-z+u)*b[0]**(z-u)
                total+=val*bcoeff*mono
    return total*b[0]**(k-m)*c[0]**(deg_c-h+m)

def rank(mat):
    n=0
    for col in range(len(mat[0])):
        pivot=next((j for j in range(n,len(mat)) if mat[j][col]),None)
        if pivot is None:continue
        mat[pivot],mat[n]=mat[n],mat[pivot]
        for j in range(n+1,len(mat)):
            f=F(mat[j][col],mat[n][col])
            mat[j]=[a-b*f for a,b in zip(mat[j],mat[n])]
        n+=1
    return n

rng=Random(20261231)
def check(L,H,jump,offset,ys):
    i=32*L+3
    r=L*jump+1
    x=r+offset-min(ys)
    t=i-r
    h=t+x+sum(ys)-i-H
    labels=[]
    for p in range(2):
        y,v=ys[p],ys[1-p]
        k=x+y-r
        assert 0<=k<=t and y<r and t+k+i>h
        labels.extend((p,m,k) for m in range(max(0,h-v),min(h,k)+1))
    assert labels
    mat=[]
    for row in range(len(labels)+1):
        X,b,Y,C=((1,rng.randrange(-30,31)) for _ in range(4))
        mat.append([evaluate(h,m,i,k,t-k,ys[p],(X,b,*((C,Y) if p else (Y,C)),ys[1-p])) for p,m,k in labels])
    assert rank(mat)==len(labels)
    return len(labels)

checked=0
dim=0
for L in (8,16,32):
    for H in range(L//32+1):
        for jump in (1,2):
            y=L*jump//4+1
            for offset in (0,1,L//4):
                for yy in (y,y+1,y+L//8):
                    dim+=check(L,H,jump,offset,(y,yy))
                    checked+=1
print("Binary checks",checked,"sum of tested dimensions",dim)

L=5120*640
assert (F(3*L,8)*24)<(F(L,26400)**4)
assert F(1,8)/((1-F(96,249))*F(249,1000))==F(125,153)
assert F(1,8)/((1-F(1,16)/F(249,1000))*F(249,1000))==F(250,373)
print("Rational threshold and ratios checked")
