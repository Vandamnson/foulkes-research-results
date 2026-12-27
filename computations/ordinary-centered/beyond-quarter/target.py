"""Compute the simultaneous kernel in the actual transposed target over Q."""
from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'mixed-center'))
from mixed import direct
assert __debug__


# First two entries are H. Index 2 is w, 3 and 4 are exterior, 5 is x.
def odd(slot):
    return (1+slot[3]+slot[4])%2


def basis(n,weights):
    letters=sorted(v for v in product(*(range(min(w,1)+1) if i in (3,4)
                   else range(w+1) for i,w in enumerate(weights))) if sum(v[:5])-v[5]==3)

    def rec(n,weights,start):
        if n==0:
            if not any(weights): yield ()
            return
        for k in range(start,len(letters)):
            l=letters[k]
            if n*l[0]>weights[0]: break
            if any(x>y for x,y in zip(l,weights)): continue
            for row in rec(n-1,tuple(y-x for x,y in zip(l,weights)),k+odd(l)):
                yield (l,)+row
    yield from rec(n,weights,0)


def outputs(row):
    # direction (i,j) removes i and inserts j, except j=5 contracts x
    ops=[(1,0),(4,3),(2,0),(2,1)]
    ops+=[(i,5) for i in range(5)]
    ops+=[(i,j) for i in (3,4) for j in range(2)]+[(2,3),(2,4)]
    for op,(i,j) in enumerate(ops):
        oddop=(i in (3,4))!=(j in (3,4))
        front=0
        for k,slot in enumerate(row):
            sign=(-1)**(oddop*front)
            front+=odd(slot)
            if not slot[i] or (j==5 and not slot[5]): continue
            t=list(slot)
            sign*=t[i]
            if i==4: sign*=(-1)**t[3]
            t[i]-=1
            if j==5:
                sign*=t[j]
                t[j]-=1
            else:
                if j in (3,4) and t[j]: continue
                if j==4: sign*=(-1)**t[3]
                t[j]+=1
            t=tuple(t)
            other=row[:k]+row[k+1:]
            if odd(t):
                if t in other: continue
                crosses=sum(odd(r) for r in row[:k] if r>t)+sum(odd(r) for r in row[k+1:] if r<t)
                sign*=(-1)**crosses
            yield (op,tuple(sorted(other+(t,)))),sign


def rank(columns):
    # Integer elimination, with the least populated rows used first.
    rows={}
    for col,v in enumerate(columns):
        for key,n in outputs(v):
            r=rows.setdefault(key,Counter())
            r[col]+=n
    pivots={}
    for vec in sorted(rows.values(),key=len):
        row={i:x for i,x in vec.items() if x}
        while row:
            k=min(row)
            if k not in pivots:
                pivots[k]=row
                break
            pivot=pivots[k]
            a,b=pivot[k],row[k]
            q=gcd(a,b)
            a//=q
            b//=q
            row={j:v for j in row.keys()|pivot.keys() if (v:=a*row.get(j,0)-b*pivot.get(j,0))}
            if row:
                div=gcd(*row.values())
                if div>1: row={i:v//div for i,v in row.items()}
    return len(pivots)


if __name__=="__main__":
    count=0
    for ell,r,g,P in [(1,2,1,0),(1,2,1,1),(1,2,1,2),(1,2,2,1),(1,1,1,1),
                       (2,1,1,0),(2,1,1,1)]:
        e=g+ell+2-r-P
        f=3-r-ell
        lam=(7+P,)+(7,)*(r-1)+(6,)*f+(5,)*(ell-1)+(5-g,e)
        T=direct(5,4,lam)
        S=direct(4,5,lam)
        wt=(7,7-e,g,ell+f,ell,P)
        space=list(basis(5,wt))
        k=rank(space)
        print(lam,"weight dimension",len(space),"rank",k,"kernel",len(space)-k,"S T",S,T)
        assert len(space)-k==T
        count+=1
    print("exact transposed target comparisons",count)
