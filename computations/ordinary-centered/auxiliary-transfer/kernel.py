"""Exact weights of the auxiliary kernel, with unnormalized orbit bases."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd

@lru_cache(None)
def vectors(d,n):
    if d==1:
        return ((n,),)
    return tuple((i,)+t for i in range(n+1) for t in vectors(d-1,n-i))

def add(u,v):
    return tuple(x+y for x,y in zip(u,v))

def move(u,i,b):
    return u[:i]+(u[i]+b,)+u[i+1:]

def normalize(x):
    if not x:
        return x
    h=gcd(*x.values())
    if h>1:
        return {i:k//h for i,k in x.items()}
    return x

def rank(cols):
    piv={}
    for col in cols:
        x=dict(col)
        while x:
            i=min(x)
            if i not in piv:
                piv[i]=normalize(x)
                break
            y=piv[i]
            a,b=y[i],x[i]
            if a!=1:
                x={u:a*z for u,z in x.items()}
            for u,z in y.items():
                num=x.get(u,0)-b*z
                if num:
                    x[u]=num
                else:
                    x.pop(u,None)
            if x and (abs(a)>1 or abs(b)>1):
                x=normalize(x)
    return len(piv)

def column(mark,aux):
    out=Counter()
    for i,u in enumerate(aux):
        rest=aux[:i]+aux[i+1:]
        for j,c in enumerate(mark):
            if c:
                pair=tuple(sorted((move(mark,j,-1),move(u,j,1))))
                out[pair,rest]+=c
    return out

def weights(d,n,N):
    groups=defaultdict(list)
    for aux in combinations_with_replacement(vectors(d,n),N):
        tail=tuple(map(sum,zip(*aux)))
        for mark in vectors(d,n+2):
            shape=add(mark,tail)
            if shape==tuple(sorted(shape,reverse=True)):
                groups[shape].append((mark,aux))
    ker={}
    for w,data in groups.items():
        k=len(data)-rank(column(*args) for args in data)
        if k:
            ker[w]=k
    return len(groups),sum(len(x) for x in groups.values()),ker

def schur(d,n):
    # Branch from rank d through all interlacing children to rank one.
    def interlace(row):
        if len(row)==1:
            yield row
        else:
            from itertools import product
            for child in product(*(range(y,x+1) for x,y in zip(row,row[1:]))):
                for weight in interlace(child):
                    yield weight+(sum(row)-sum(child),)
    ch=Counter()
    for r in range(n):
        t=r-3*((n+1)%2)
        mult=sum((t-3*j)%2==0 for j in range(t//3+1))
        row=(n+2+r,n+1,n-1-r)+(0,)*max(0,d-3)
        if not mult or any(row[d:]):
            continue
        for w in interlace(row[:d]):
            if w==tuple(sorted(w,reverse=True)):
                ch[w]+=mult
    return dict(ch)

def invariants(n):
    # S^(n+2) in S^3 S^n, by the two adjacent weight spaces.
    counts=Counter(sum(t) for t in combinations_with_replacement(range(n+1),3))
    return counts[n-1]-counts[n-2]

def main():
    sizes={(2,2):18,(2,3):13,(2,4):10,(3,2):8,(3,3):4,(3,4):3,
           (4,2):5,(4,3):3,(4,4):2}
    totals=Counter()
    print("letters slots-after-mark n    weights    columns    kernel-weights    max-defect")
    for (d,N),end in sizes.items():
        for n in range(1,end+1):
            w,c,k=weights(d,n,N)
            if N==2:
                assert k==schur(d,n),(d,n,k,schur(d,n))
            if N==3 and d==2:
                a=invariants(n)
                assert k==({(2*n+1,2*n+1):a} if a else {}),(n,k,a)
            if N==3:
                assert all(s[0]-s[1]<=3*sum(s[2:]) for s in k)
            if N==4:
                assert all(3*sum(s[2:])>=n for s in k)
            print(f"{d:6} {N:12} {n:3} {w:9} {c:10} {len(k):17} {max(k.values(),default=0):12}",flush=True)
            totals.update(tests=1,weights=w,columns=c,deficient=len(k))
    print(dict(totals))
    print("All checks passed.")
if __name__=="__main__":
    main()
