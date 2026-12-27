"""Independent character tests of the two column removal and change of width."""
from collections import Counter
from itertools import combinations_with_replacement,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'mixed-center'))
from mixed import direct,mixed,perms
assert __debug__


def vectors(r,n):
    if r==0:
        if n==0: yield ()
    else:
        for k in range(n+1):
            for a in vectors(r-1,n-k): yield (k,)+a


def poly(s,t,k,p,q,odd):
    slots=[]
    for i,j in product(range(1+odd),repeat=2):
        for a in vectors(p,s-i):
            for b in vectors(q,t-j):
                slots.append((i,j)+a+b)
    C=Counter()
    for sel in combinations_with_replacement(slots,k):
        if any(i==j and (i[0]+i[1])%2 for i,j in zip(sel,sel[1:])): continue
        C[tuple(map(sum,zip(*sel)))]+=1
    return C


def char(row,p,q,odd):
    C=Counter({(0,)*(p+q+2):1})
    for (s,t),k in Counter(row).items():
        R=poly(s,t,k,p,q,odd)
        D=Counter()
        for a,n in C.items():
            for b,m in R.items():
                D[tuple(v+w for v,w in zip(a,b))]+=n*m
        C=D
    return C


def extract(C,i,j,a,b):
    return sum(c*d*C[(i,j)+tuple(x+y for x,y in zip(a+b,u+v))]
               for u,c in perms(len(a)) for v,d in perms(len(b)))


if __name__=="__main__":
    pairs=positive=strict=0
    for row in ([(2,1),(1,2)],[(2,1)]*2+[(1,2)],[(2,1)]+[(1,2)]*2,
                [(2,1),(2,2),(0,2)],[(2,2),(1,2),(2,1)],
                [(2,1),(1,2),(3,2)],[(2,1),(2,1),(1,2),(1,2)]):
        h=sum(s for s,t in row)
        v=sum(t for s,t in row)
        p=min(3,len(row),sum(s>0 for s,t in row))
        q=min(3,len(row))
        ordinary=char(row,p,q,False)
        upper=char(row,p,q,True)
        for a,b in product(vectors(p,h),vectors(q,v)):
            if any(tuple(sorted(r,reverse=True))!=r for r in (a,b)): continue
            l=sum(x>0 for x in a)
            r=sum(x>0 for x in b)
            A=extract(ordinary,0,0,a,b)
            U=extract(upper,l,r,tuple(max(x-1,0) for x in a),tuple(max(x-1,0) for x in b))
            assert 0<=A<=U,(row,a,b,A,U)
            pairs+=1
            positive+=A>0
            strict+=U>A
    print("list and shape tests",pairs,"positive",positive,"strict upper bounds",strict)
    tot=0
    slow = "--extended" in sys.argv
    for a,b in ((3,5),(4,5),(4,7)):
        if b==7 and not slow: continue
        d=b-a+1
        for ell,r in ((1,1),(1,2),(2,1)):
            if ell+r>a-1: continue
            f=a-1-ell-r
            for g in (1,2):
                for e in (1,2):
                    v=g+ell+d-e
                    if v<r or b-g<e: continue
                    theta=(v-r+1,)+(1,)*(r-1)
                    sig=(g+1,)+(1,)*(ell-1)
                    lam=tuple(b+1+t for t in theta)+(b+1,)*f+tuple(b+1-s for s in sig[::-1])+(e,)
                    assert sum(lam)==a*b
                    target=direct(b,a,lam)
                    pos=(b+2,)*(d-1)+(b+2-e,g+2)+(2,)*(ell-1)+(1,)*f
                    neg=tuple(t-1 for t in theta if t>1)
                    assert target==mixed(b,d+1,-1,pos,neg)
                    tot+=1
    print("direct target checks at b+2",tot)
