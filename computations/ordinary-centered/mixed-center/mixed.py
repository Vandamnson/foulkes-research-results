"""Check the mixed formula by direct weight enumeration in both alphabets."""
from functools import cache
from itertools import product,permutations
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-labels'))
from cycle import alpha as monomials,weight
assert __debug__


@cache
def perms(n):
    return tuple((tuple(t[i]-i for i in range(n)),
                  (-1)**sum(t[i]>t[j] for i in range(n) for j in range(i+1,n)))
                 for t in permutations(range(n)))


def direct(n,d,lam):
    out=0
    for shift,sign in perms(len(lam)):
        w=tuple(sorted((v+t for v,t in zip(lam,shift)),reverse=True))
        if min(w)>=0:
            out+=sign*weight(n,d,w)
    assert out>=0
    return out


@cache
def mixed_weight(n,d,eps,x,y):
    assert sum(x)-sum(y)==n*d
    if n==0: return int(sum(x)+sum(y)==0)
    if n==1: return 1
    val=0
    for l in range(1,n+1):
        for v in product(*(range(b//l+1) for b in y)):
            yy=tuple(sorted((b-l*j for j,b in zip(v,y)),reverse=True))
            for u in monomials(d+sum(v),len(x)):
                xx=tuple(a-l*i for a,i in zip(x,u))
                if min(xx)<0: continue
                xx=tuple(sorted(xx,reverse=True))
                val+=eps**(l-1)*mixed_weight(n-l,d,eps,xx,yy)
    assert val>=0 and val%n==0
    return val//n


@cache
def corrections(r,s,apply=True):
    C=Counter()
    for x,px in perms(r):
        for y,py in perms(s):
            C[x,y]=px*py
    if apply:
        for i in range(r):
            for j in range(s):
                for (x,y),z in list(C.items()):
                    if z:
                        a=x[:i]+(x[i]-1,)+x[i+1:]
                        b=y[:j]+(y[j]-1,)+y[j+1:]
                        C[a,b]-=z
    return tuple((x,y,z) for (x,y),z in C.items() if z)


def mixed(n,d,eps,a,b,apply=True):
    out=0
    for u,v,sign in corrections(len(a),len(b),apply):
        x=tuple(sorted((p+i for p,i in zip(a,u)),reverse=True))
        y=tuple(sorted((p+i for p,i in zip(b,v)),reverse=True))
        if min(x+y)<0: continue
        out+=sign*mixed_weight(n,d,eps,x,y)
    return out


def grid():
    trials=odd=ties=zeros=positive=loss=changed=0
    for n in (3,4,5,6):
        for r in range(2,min(n,3)+1):
            for s in range(min(n-r,2)+1):
                for c in (1,2,3):
                    for d in (1,2):
                        if n*(c+d)>20: continue
                        for b in product(range(c+1),repeat=s):
                            if tuple(sorted(b,reverse=True))!=b: continue
                            for a in monomials(n*d+sum(b),r):
                                if tuple(sorted(a,reverse=True))!=a: continue
                                lam=tuple(c+p for p in a)+(c,)*(n-r-s)+tuple(c-j for j in reversed(b))
                                eps=(-1)**c
                                t=direct(n,d+c,lam)
                                assert t==mixed(n,d,eps,a,b),(n,d,c,a,b)
                                trials+=1
                                odd+=c%2
                                ties+=int(s==2 and b[0]==b[1]>0)
                                zeros+=int(lam[-1]==0)
                                positive+=int(t>0)
                                if s and sum(b):
                                    free=mixed(n,d,eps,a,b,False)
                                    assert free>=t
                                    loss+=int(free>t)
                                if c%2:
                                    changed+=int(mixed(n,d,1,a,b)!=t)
    print('Mixed identity:',trials,'labels,',positive,'positive,',odd,'odd bases')
    print('Tied positive deficits:',ties,'labels with zero parts:',zeros)
    print('Omitting contractions changes',loss,'values. Ignoring parity changes',changed)


if __name__=='__main__':
    grid()

