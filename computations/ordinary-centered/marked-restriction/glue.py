"""Direct extension equations including the midpoint and the pole."""
from collections import Counter
from itertools import combinations_with_replacement,product
from math import comb,prod
from pathlib import Path
import sys
from row import source
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'averaged-pairs'))
from flags import basis,reduce_column

assert __debug__

def add(x,y):
    return tuple(i+j for i,j in zip(x,y))

def shifts(monom):
    # Send w_i to w_i+s_i*v at every site.
    w=monom[1:]
    for v in product(*(range(i+1) for i in w)):
        t=(monom[0]+sum(v),)+tuple(i-j for i,j in zip(w,v))
        yield t,v,prod(comb(i,j) for i,j in zip(w,v))

def translate(sites,nu):
    if not sites:
        yield (), (0,)*len(nu),1
        return
    for m,w,c in shifts(sites[0]):
        for r,v,d in translate(sites[1:],nu):
            yield tuple(sorted((m,)+r)),add(w,v),c*d

def column(sites,b,nu):
    out=Counter()
    # Orbit averages permit derivatives at one site followed by re-sorting.
    for i,m in enumerate(sites):
        rest=sites[:i]+sites[i+1:]
        for j,u in enumerate(m):
            if not u: continue
            t=list(m)
            t[j]-=1
            out[0,j,tuple(sorted((tuple(t),)+rest))]+=u
            if j>=2:
                t[j-1]+=1
                out[1,j,tuple(sorted((tuple(t),)+rest))]+=u
        if sum(m)==b:
            for r,v,c in translate(rest,nu):
                u=add(v,m[1:])
                if sum(u)%2:
                    out[3,u,r]+=c*2**(sum(nu)-sum(v))
    if sum(nu)>b:
        for r,v,c in translate(sites,nu):
            if sum(v)>b:
                out[2,v,r]+=c
    return out

def check(a,b,x,nu):
    B=b+x
    A=a*b-B-sum(nu)
    p=sum(nu)
    if A<B or B<max(nu,default=0) or (a-1)*b<x+p:
        return
    rows=(b*(a-1)-x-p,x)+nu
    bank=[{} for _ in range(3)]
    total=0
    for term in basis(a-1,b,rows):
        sites=tuple(t[1:] for t in term)
        u=column(sites,b,nu)
        for i,r in enumerate(bank):
            reduce_column(r,{k:v for k,v in u.items() if k[0]<=i+1})
        total+=1
    j=source(a,b,(A,B)+nu)-source(a,b-1,(A-a,B)+nu)
    h=source(a,b-1,(B-1,A-a+1)+nu)
    d,e,f=(total-len(r) for r in bank)
    assert f==j+h,(a,b,B,nu,j,h,d,e,f)
    return d,e,f,h

if __name__=='__main__':
    seen=set()
    for a,b in [(4,3),(4,4),(4,5),(5,3),(5,4),(5,5),(6,4)]:
        c=Counter()
        for l in range(min(2,a-2)+1):
            for x in range(b+3):
                for t in combinations_with_replacement(range(1,b+x+1),l):
                    if x+sum(t)>10:continue
                    nu=t[::-1]
                    ans=check(a,b,x,nu)
                    if ans is None:continue
                    d,e,f,h=ans
                    c['labels']+=1
                    c['surviving']+=f-h
                    c['lift obstruction']+=h
                    c['pole']+=d-e
                    c['overlap']+=e-f
                    for key,yes in [('pole',d>e),('overlap',e>f),('both',d>e>f),
                                    ('beyond boundary',x+max(t,default=0)>b and e>f and f>h)]:
                        if yes and key not in seen:
                            print(key,a,b,'x',x,nu,'capped, regular, glued, lift loss',*ans)
                            seen.add(key)
        print((a,b),dict(c))
