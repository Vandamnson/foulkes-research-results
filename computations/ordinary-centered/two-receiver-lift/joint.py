"""Simultaneous ranks in selected weights, keeping both donors' incidence sets."""
from collections import Counter
from functools import cache
from itertools import combinations,product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plane-transfer'))
from ranks import derivative,multisets,rank,prime
from chart import sign
assert __debug__

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))

def orient(M,alt):
    if not alt:return 1
    if len(set(M))<len(M):return 0
    return sign(M)

@cache
def moves(m,kind):
    if kind==3:return (((),(),m,1),)
    ans=[]
    for u,M,c in derivative(m):
        if kind==0:
            for w,N,b in derivative(M):
                ans.append((u,w,N,b*c))
        elif kind==1:ans.append((u,(),M,c))
        else:ans.append(((),u,M,c))
    return ans

@cache
def expand(X,kind,alt):
    ans=Counter()
    for path in product(*(moves(m,kind) for m in X)):
        M=tuple(t[2] for t in path)
        c=orient(M,alt)
        if c:
            u=tuple(map(sum,zip(*(t[0] for t in path))))
            w=tuple(map(sum,zip(*(t[1] for t in path))))
            ans[u,w,tuple(sorted(M))]+=c*prod(t[3] for t in path)
    return tuple((u,w,M,c) for (u,w,M),c in ans.items() if c)

@cache
def groupings(a,r):
    m=a-1-a%2
    I=set(range(a))
    out=[]
    for X in combinations(range(a),m-r):
        for Y in combinations(sorted(I-set(X)),r):
            R=I-set(X+Y)
            for Z in combinations(sorted(R),r):
                T=tuple(sorted(R-set(Z)))
                out.append(((X,Y,Z,T),sign(X+Y+Z+T)))
    return out

def column(M,r):
    a=len(M)
    alt=a%2
    v=Counter()
    # Use normalized symmetrization or alternation within each of the
    # four groups. The shared orbit denominator is immaterial to rank.
    for groups,sg in groupings(a,r):
        blocks=[expand(tuple(M[i] for i in Y),k,alt) for k,Y in enumerate(groups)]
        for p,q,s,t in product(*blocks):
            u=plus(p[0],q[0]) if q[0] else p[0]
            w=plus(p[1],s[1]) if s[1] else p[1]
            v[r,u,w,p[2],q[2],s[2],t[2]]+=(sg if alt else 1)*p[3]*q[3]*s[3]*t[3]
    return {k:c for k,c in v.items() if c}

def check(a,h,wt=None):
    d=a-2-a%2
    if wt is None:wt=tuple((a*d+h-i-1)//h for i in range(h))
    X=[M for M in multisets(a,h,d,wt) if orient(M,a%2)]
    assert X
    cols=[{} for _ in X]
    ranks=[]
    for r in reversed(range(2+a%2)):
        part=[column(M,r) for M in X]
        ranks.append(rank(part))
        for V,v in zip(cols,part):V.update(v)
        if ranks[-1]==len(X)-int(h==a and not a%2):break
    k=rank(cols)
    assert k==len(X)-int(h==a and not a%2)
    print('a',a,'d',d,'weight',wt,'inputs',len(X),'ranks starting at least overlap',*ranks,
          'joint rank mod',prime,k,flush=True)
    expand.cache_clear()
if __name__=='__main__':
    for a,h in [(4,2),(4,3),(4,4),(5,3),(5,4),(5,5),(6,2)]:
        check(a,h)
    check(6,3,(17,5,2))
    check(7,3,(15,8,5))
