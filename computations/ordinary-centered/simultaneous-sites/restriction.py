"""Full column rank over a finite field certifies an integer minor over the rationals."""
from itertools import product
from math import comb
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-labels'))
from cycle import alpha
assert __debug__
prime=1000003


def rank(columns):
    basis={}
    for v in columns:
        row={k:a%prime for k,a in v.items() if a%prime}
        while row:
            pivot=min(row)
            x=row[pivot]
            if pivot not in basis:
                r=pow(x,-1,prime)
                basis[pivot]={k:a*r%prime for k,a in row.items()}
                break
            for k,a in basis[pivot].items():
                z=(row.get(k,0)-x*a)%prime
                if z: row[k]=z
                else: row.pop(k,None)
    return len(basis)


def trial(h,n,r,m):
    d=n-h
    # C has rows 1,i,...,i^(h-1) for i=0,...,n-1.
    B=[[(-1)**i*comb(n-1,i)*i**j for j in range(d)] for i in range(n)]
    assert all(sum(i**k*B[i][j] for i in range(n))==0 for k in range(h) for j in range(d))
    def column(exps):
        p={():1}
        for idx,e in enumerate(exps):
            i,letter=divmod(idx,r)
            for _ in range(e):
                q=Counter()
                for key,coef in p.items():
                    for j,x in enumerate(B[i]):
                        if x: q[tuple(sorted(key+(r*j+letter,)))]+=coef*x
                p=q
        return p
    words=[e for e in alpha(m,r*n) if all(sum(e[i:i+r])!=1 for i in range(0,r*n,r))]
    return rank(column(e) for e in words),len(words)


if __name__=='__main__':
    count=size=0
    for h in (1,2,3):
        for r in (1,2):
            for m in range(2,6 if r==1 else 4):
                for t in (0,1):
                    n=m+2*h-1+t
                    x,y=trial(h,n,r,m)
                    assert x==y,(h,n,r,m,x,y)
                    count+=1
                    size+=y
    print('Exact rank certificates at the bound and one column above:',count)
    print('Independent monomials certified across cases:',size)
    for h in [1,2,3]:
        n=2*h
        x,y=trial(h,n,1,2)
        print('One column below in degree two. h',h,'n',n,'rank modulo',prime,x,'out of',y)

