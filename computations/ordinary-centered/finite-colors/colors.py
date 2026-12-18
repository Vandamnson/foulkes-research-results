"""Exact finite conditioned expansion including two alphabets and Weyl signs."""
from functools import cache
from itertools import product
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'free-deficits'))
from slice import shifts,coefficient
from mixed import mixed
assert __debug__


@cache
def gaussian(n,d):
    if min(n,d)==0:
        return (1,)
    # G(n,d)=G(n,d-1)+t^d G(n-1,d)
    x,y=gaussian(n,d-1),gaussian(n-1,d)
    out=[0]*(n*d+1)
    for i,w in enumerate(x):
        out[i]+=w
    for j,w in enumerate(y):
        out[j+d]+=w
    assert out==out[::-1]
    return tuple(out)


def conv(x,y,limit):
    out=[0]*(min(limit+1,len(x)+len(y)-1))
    for i,a in enumerate(x[:limit+1]):
        for j,b in enumerate(y[:limit+1-i]):
            out[i+j]+=a*b
    return tuple(out)


@cache
def raw(n,d,r,color,limit):
    # Fix the numbers of occurrences of every nonzero color first.
    zero=(0,)*len(color)
    dp={(0,zero):(1,)}
    for t in product(*(range(j+1) for j in color)):
        width=d-sum(t[:r])+sum(t[r:])
        if not any(t) or width<0:
            continue
        nxt=dp.copy()
        for (j,w),v in dp.items():
            for h in range(1,n-j+1):
                new=tuple(a+h*b for a,b in zip(w,t))
                if any(a>b for a,b in zip(new,color)):
                    break
                term=conv(v,gaussian(h,width),limit)
                key=(j+h,new)
                old=nxt.get(key,())
                nxt[key]=tuple((term[k] if k<len(term) else 0)+(old[k] if k<len(old) else 0)
                              for k in range(max(len(old),len(term))))
        dp=nxt
    by_j={}
    for (j,w),v in dp.items():
        if w==color:
            by_j[j]=conv(v,gaussian(n-j,d),limit)
    return by_j


def count(n,d,mu,eta):
    r=len(mu)
    levels=[0]*(n+1)
    for shift,sign in shifts(r,len(eta),True):
        w=tuple(a+b for a,b in zip(mu+eta,shift))
        if min(w)<0:
            continue
        for j,poly in raw(n,d,r-1,w[1:],max(16,w[0])).items():
            if len(poly)>w[0]:
                levels[j]+=sign*poly[w[0]]
    return levels


def checks():
    trials=ties=cancel=positive=independent=0
    for n,d in ((4,2),(5,2),(5,3),(6,3),(7,4)):
        for tail in ((),(1,),(2,),(2,2)):
            for eta in ((),(1,),(2,),(2,1),(2,2),(3,)):
                if 2+len(tail)+len(eta)>n:
                    continue
                for m in range(max((1,)+tail),min(12,(n*d+sum(eta)-sum(tail))//2)+1):
                    mu=(m,)+tail
                    L=n*d+sum(eta)-sum(mu)
                    levels=count(n,d,mu,eta)
                    v=sum(levels)
                    assert v>=0 and v==coefficient(mu,eta,d,n),(n,d,mu,eta,v)
                    if n*d+sum(eta)<=14:
                        assert v==mixed(n,d,1,(L,)+mu,eta)
                        independent+=1
                    cancel+=min(levels)<0
                    positive+=v>0
                    ties+=len(eta)>1 and len(set(eta))==1
                    trials+=1
    print('Conditioned Schur extractions',trials,'mixed cross-checks',independent)
    print('Positive values',positive,'tied deficits',ties,'negative levels before summing',cancel)
    assert cancel and ties
    examples=0
    for a in (5,6,7,8):
        for q in (1,2):
            d=a-2
            for beta in ((),(1,),(2,)):
                for mu in ((a,),(a,1),(a+1,2)):
                    if a*(d+q)+sum(beta)-sum(mu)<mu[0]:
                        continue
                    s=sum(count(a,d+q,mu,beta))
                    t=sum(count(a+q,d,mu,(2,)*q+beta))
                    assert 0<=s<=t
                    examples+=1
                    if a in (5,8) and q==2 and mu==(a+1,2):
                        print('a',a,'q',q,'mu',mu,'beta',beta,'S',s,'T',t)
    print('Ordinary comparisons',examples)


if __name__=='__main__':
    checks()

