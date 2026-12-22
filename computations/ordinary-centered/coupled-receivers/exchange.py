"""Exact ranks of the decisive three-slot implication, with both swap signs."""
from itertools import product
from math import gcd
from functools import reduce
from collections import defaultdict

assert __debug__


def comps(n,l):
    if l==1:
        yield (n,)
    else:
        for x in range(n+1):
            for v in comps(n-x,l-1):
                yield (x,)+v


def E(poly,i,j):
    out=defaultdict(int)
    for mon,coef in poly.items():
        for t,x in enumerate(mon[j]):
            if not x:
                continue
            new=[list(v) for v in mon]
            new[i][t]+=1
            new[j][t]-=1
            out[tuple(tuple(v) for v in new)] += coef*x
    return {key:c for key,c in out.items() if c}


def push(cols, col):
    # Rational elimination with primitive integer columns.
    while col:
        m=min(col)
        if m not in cols:
            cols[m]=col
            return 1
        aux=cols[m]
        x,y=col[m],aux[m]
        col={a:col.get(a,0)*y-aux.get(a,0)*x for a in col.keys()|aux.keys()}
        g=reduce(gcd,col.values(),0)
        col={a:v//g for a,v in col.items() if v}
    return 0


def ranks(d,n,sign):
    mons=list(comps(d,n))
    root={}
    both={}
    count=a=b=0
    # slots (u,i,p). The two old slots have swap sign sign.
    for u,i,p in product(mons,repeat=3):
        if i>p or i==p and sign<0:
            continue
        f={(u,i,p):1}
        if i!=p:
            f[u,p,i]=sign
        g=E(f,2,1)
        h=E(E(f,0,1),2,1)
        assert h == E(g,0,1)
        count+=1
        a+=push(root,g)
        b+=push(both,h)
    return count,a,b


if __name__=="__main__":
    print("letters degree dimension root-rank double-rank wrong-sign-loss")
    for n,limit in [(2,10),(3,5),(4,3)]:
        for d in range(1,limit+1):
            size,a,b=ranks(d,n,(-1)**d)
            _,x,y=ranks(d,n,(-1)**(d-1))
            print(n,d,size,a,b,x-y,flush=True)
            assert a==b and x>=y
