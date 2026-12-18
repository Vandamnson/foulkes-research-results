"""All binary weights by counting colored exterior sites and complementary powers."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed,perms
assert __debug__


def add(C,P,sign=1,shift=0):
    for i,v in P.items():
        if v:
            C[i+shift]+=sign*v


def tensor(P,Q):
    C=Counter()
    for i,v in P.items():
        if v:
            add(C,Q,v,i)
    return C


def desc(v):
    return tuple(sorted(v,reverse=True))


@cache
def exterior(f,h):
    if h<0 or f+1<h:
        return {}
    if h==0 or h==f+1:
        return {0:1}
    # Choose h distinct weights. After subtracting the staircase we
    # count partitions in a rectangle of width f+1-h and height h.
    w=f+1-h
    p=[1]+[0]*(w*h)
    for j in range(1,h+1):
        for i in range(w*h,w+j-1,-1):
            p[i]-=p[i-w-j]
        for i in range(j,w*h+1):
            p[i]+=p[i-j]
    return {w*h-2*i:v for i,v in enumerate(p) if v}


@cache
def colored(f,s,p,y):
    if s==0:
        return {0:1} if sum(p+y)==0 else {}
    if s>sum(p+y):
        return {}
    # Exterior Newton recurrence on all nonzero colors, without
    # replacing any individual mode by the leading approximation.
    C=Counter()
    for j in range(1,s+1):
        for t in product(*(range(v//j+1) for v in p+y)):
            if not any(t):
                continue
            i=sum(t[:len(p)])
            d=f+sum(t)-2*i
            if d<0:
                continue
            rem=tuple(a-j*b for a,b in zip(p+y,t))
            R=colored(f,s-j,desc(rem[:len(p)]),desc(rem[len(p):]))
            if R:
                for v in range(d,-d-1,-2):
                    add(C,R,(-1)**(j-1),v*j)
    assert all(t>=0 and t%s==0 for t in C.values())
    return {k:t//s for k,t in C.items() if t}


@cache
def raw(n,f,p,y):
    C=Counter()
    for j in range(max(0,n-f-1),min(n,sum(p+y))+1):
        add(C,tensor(colored(f,j,p,y),exterior(f,f+1-n+j)))
    return C


@cache
def corrections(p,y):
    r=len(p)
    C=Counter()
    for x,sg in perms(r):
        for v,sig in perms(len(y)):
            t=tuple(a+b for a,b in zip(p+y,x+v))
            if min(t,default=0)>=0:
                C[t,0]+=sg*sig
    factors=[((i,),h) for i in range(r+len(y)) for h in (-1,1)]
    factors+=[((i,j),0) for i in range(r) for j in range(r,r+len(y))]
    for positions,h in factors:
        for (t,k),coef in list(C.items()):
            if coef and all(t[i] for i in positions):
                C[tuple(z-int(i in positions) for i,z in enumerate(t)),k+h]-=coef
    out=Counter()
    for (t,k),coef in C.items():
        out[desc(t[:r]),desc(t[r:]),k]+=coef
    return [(u,v,k,z) for (u,v,k),z in out.items() if z]


def character(n,f,p,y):
    C=Counter()
    for u,v,k,sg in corrections(p,y):
        add(C,raw(n,f,u,v),sg,k)
    assert all(v==C[-k] for k,v in C.items())
    deg=n*f+sum(y)-sum(p)
    assert all(not v or (k-deg)%2==0 for k,v in C.items())
    return {k:C[k]-C[k+2] for k in range(deg%2,deg+1,2)}


def trial(a,q,c,p,beta):
    b=a+q
    source=character(a,b-c,p,beta)
    target=character(b,a-c,p,(c,)*q+beta)
    size=a*(b-c)+sum(beta)-sum(p)
    total=nonzero=strict=cross=0
    for k,v in source.items():
        B=(size-k)//2
        if B<max(p,default=0):
            continue
        assert 0<=v<=target[k],(a,q,c,p,beta,k,v,target[k])
        if c==1 and not p:
            assert v==target[k]
        if (a<=5 and q<=2 and c==1 and size<=25 and k<=7) or (c>=3 and q==1 and a==c+1 and len(p)+len(beta)<=1 and k<=3):
            label=(size-B,B)+p
            assert v==mixed(a,b-c,-1,label,beta)
            assert target[k]==mixed(b,a-c,-1,label,(c,)*q+beta)
            cross+=2
        total+=1
        nonzero+=v>0
        strict+=v<target[k]
    return total,nonzero,strict,cross


if __name__=='__main__':
    for c,shapes in [(1,[((),()),((),(1,)),((),(1,1)),((1,),()),((2,),()),
                        ((1,),(1,)),((2,1),()),((1,1),(1,))]),
                     (3,[((),()),((1,),()),((),(1,)),((),(2,)),((1,),(1,))]),
                     (5,[((),(3,)),((1,),(2,))])]:
        count=0
        tally=[0]*4
        for p,beta in shapes:
            for q in ((1,2,3) if c==1 else (1,2) if c==3 else (1,)):
                for a in (4,5,6,8,10,12,16,24):
                    if a<max(c+1,2+len(p)+len(beta)):
                        continue
                    obs=trial(a,q,c,p,beta)
                    count+=1
                    tally=[v+w for v,w in zip(tally,obs)]
                raw.cache_clear()
                colored.cache_clear()
        print('Common length',c,'groups',count,'weights',tally[0],
              'positive sources',tally[1],'strict',tally[2],'mixed checks',tally[3],flush=True)

