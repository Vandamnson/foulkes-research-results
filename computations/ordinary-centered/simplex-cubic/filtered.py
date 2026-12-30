"""Independent elimination of translation and transverse raising derivations."""
from collections import defaultdict
from functools import lru_cache
from math import gcd, comb

def partitions(B,C,n,c,low=(0,1)):
    if not B+C:
        yield ()
        return
    if not n or B+C>n*c: return
    for i in range(low[0], min(B,c)+1):
        for j in range(low[1] if i==low[0] else 0,min(C,c-i)+1):
            for t in partitions(B-i,C-j,n-1,c,(i,j)):
                yield ((i,j),)+t

@lru_cache(None)
def expand(u):
    if type(u) is tuple and len(u)==2 and type(u[0]) is int:
        B,C=u
        if not B+C: return {():1}
        e=int(B>0)
        ans=defaultdict(int)
        for i in range(e,B+1):
            for j in range(1-e,C+1):
                if i+j<2: continue
                a=comb(B-e,i-e)*comb(C-1+e,j-1+e)
                for t,x in expand((B-i,C-j)).items():
                    ans[tuple(sorted(((i,j),)+t))]+=a*x
        return dict(ans)
    if not u: return {():1}
    if len(u)==1: return expand(u[0])
    ans=defaultdict(int)
    for t,x in expand(u[0]).items():
        for v,y in expand(u[1:]).items():
            ans[tuple(sorted(t+v))]+=x*y
    return dict(ans)

class Span(dict):
    def insert(self,row):
        row=dict(row)
        while row:
            i=max(row)
            if i not in self:
                self[i]=row
                return
            old=self[i]
            g=gcd(row[i],old[i])
            a,b=old[i]//g,row[i]//g
            keys=set(row)|set(old)
            row={k:c for k in keys if (c:=row.get(k,0)*a-old.get(k,0)*b)}
            if row:
                h=gcd(*row.values())
                if h>1: row={k:v//h for k,v in row.items()}

def orders(B,C,n,c):
    basis=list(partitions(B,C,n,c))
    deriv=defaultdict(lambda:defaultdict(int))
    for j,m in enumerate(basis):
        for i,(x,y) in enumerate(m):
            for k,(a,b,d) in enumerate(((x-1,y,x),(x,y-1,y),(x+1,y-1,y))):
                if not d: continue
                u=tuple(sorted(m[:i]+m[i+1:]+(((a,b),) if a+b else ())))
                deriv[(k,u)][j]+=d
    S=Span()
    for row in deriv.values(): S.insert(row)
    out=[]
    if len(S)==len(basis): return out
    T=defaultdict(lambda:defaultdict(int))
    for j,m in enumerate(basis):
        for u,v in expand(m).items():
            T[u][j]=v
    for u in sorted(T, key=len, reverse=True):
        size=len(S)
        S.insert(T[u])
        if len(S)>size: out.append(len(u))
        if len(S)==len(basis): break
    assert len(S)==len(basis)
    return sorted(out)

def forecast(b,B,C):
    e=C%2
    q,c=B-C-3*e,b-C-2*e
    L=max(0,(q-c+1)//2)
    d=q-6*L
    if min(c,q,d)<0: return []
    return sorted(C+e+3*L+j+(d-3*j)//2 for j in range(d//3+1) if not (d-3*j)%2)

l=0
for b in range(3,10+1):
    for C in range(b+1):
        for B in range(C,(3*b-C)//2+1):
            p=forecast(b,B,C)
            x=orders(B,C,3,b)
            y=orders(B,C,b,3)
            assert p==x and len(x)<=len(y) and all(v>=w for v,w in zip(x,y)),(b,B,C,p,x,y)
            l+=1
    print("b", b, "cumulative shapes checked", l)
