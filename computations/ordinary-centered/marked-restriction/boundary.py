"""The marked-site boundary by independent symmetric-group characters."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import factorial, prod
from pathlib import Path
from runpy import run_path

pleth=run_path(str(Path(__file__).resolve().parents[1]/'linear-output'/'characters.py'))['pleth']

assert __debug__

@cache
def classes(n,k):
    if n==0:
        return ((),)
    return tuple((i,)+w for i in range(1,min(n,k)+1) for w in classes(n-i,i))

@cache
def series(cycles,bound):
    # Symmetric powers of the sum-zero representation on a permutation.
    if not cycles:
        return (1,)+(0,)*bound
    h=[1,-1]+[0]*bound
    for x in cycles:
        for i in range(x,bound+1):
            h[i]+=h[i-x]
    return tuple(h[:bound+1])

def det(matrix):
    n=len(matrix)
    if n<1:
        return 1
    # Fraction-free elimination with row pivoting.
    scale=sg=1
    for j in range(n-1):
        i=next((i for i in range(j,n) if matrix[i][j]),None)
        if i is None:
            return 0
        if i!=j:
            matrix[i],matrix[j]=matrix[j],matrix[i]
            sg=-sg
        v=matrix[j][j]
        for r in range(j+1,n):
            u=matrix[r][j]
            for s in range(j+1,n):
                t=v*matrix[r][s]-u*matrix[j][s]
                assert not t%scale
                matrix[r][s]=t//scale
        scale=v
    return sg*matrix[-1][-1]

@cache
def centered(n,x,nu,sign=False):
    if len(nu)>max(n-1,0) or x<0:
        return 0
    if n==0:
        return int(not nu and x==0)
    out=0
    for c in classes(n,n):
        h=series(c,max(x,len(nu)+max(nu,default=0)))
        w=prod(j**v*factorial(v) for j,v in Counter(c).items())
        r=det([[h[z-i+j] if z-i+j>=0 else 0 for j in range(len(nu))]
                 for i,z in enumerate(nu)])
        out+=(factorial(n)//w)*h[x]*r*(-1)**((n-len(c))*int(sign))
    assert out>=0 and out%factorial(n)==0
    return out//factorial(n)

def ins(n,theta):
    rank=0
    for r in range(n+1):
        hom=int(r>=2 and theta==(1,)*(r-1))
        rank=centered(r,0,theta,True)-rank-hom
        assert rank>=0
    return rank

def boundary(a,x,nu):
    n=a-1
    q=nu[0]
    if q%2==0:
        return 0
    if x:
        return centered(n-1,0,nu[1:])
    theta=tuple(q-y for y in reversed(nu+(0,)*(n-1-len(nu))) if y<q)
    return ins(n-1,theta)

def run(a,b):
    s=Counter()
    for x in range(b):
        q=b-x
        for r in range(a-2):
            for lower in combinations_with_replacement(range(1,q+1),r):
                nu=(q,)+lower[::-1]
                B=b+x
                A=a*b-B-sum(nu)
                if A-B<a-1:
                    continue
                j=pleth(a,b,(A,B)+nu,0)
                if A-a>=B:
                    j-=pleth(a,b-1,(A-a,B)+nu,0)
                i=centered(a-1,x,nu)
                v=boundary(a,x,nu)
                assert i-v==j,(a,b,B,nu,i,v,j)
                s['labels']+=1
                s['unrestricted']+=i
                s['removed']+=v
                s['surviving']+=j
                if v:
                    s['corrections']+=1
                    s['tied corrections']+=int(x==0)
                if not x and q%2 and v<centered(a-2,0,nu[1:]):
                    s['tied losses below full projection']+=1
    print((a,b),dict(s))

if __name__=='__main__':
    for a in range(4,8):
        for b in range(a-1,a+2):
            run(a,b)
