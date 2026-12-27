"""Check the finite source identity by mixed weights and exterior characters."""
from collections import Counter
from functools import cache
from itertools import product,combinations,combinations_with_replacement
from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'mixed-center'))
from mixed import mixed,perms,direct
sys.path.insert(0,str(base/'hook-rank'))
from characters import parts
assert __debug__


def partitions(n):
    for k in range(1,n+1): yield from parts(n,k,n)


def transpose(a):
    return tuple(sum(x>=j for x in a) for j in range(1,a[0]+1))


@cache
def schur(a,r):
    # Branch off the last letter.
    if len(a)>r: return Counter()
    if r==0: return Counter({():1})
    b=a+(0,)*(r-len(a))
    out=Counter()
    for row in product(*(range(b[i+1],b[i]+1) for i in range(r-1))):
        t=sum(b)-sum(row)
        for w,z in schur(tuple(i for i in row if i),r-1).items():
            out[w+(t,)]+=z
    return out


def multiplicities(tau,p,r):
    e=Counter()
    for cols in combinations(combinations_with_replacement(range(r),2),p):
        v=Counter(i for col in cols for i in col)
        e[tuple(v[i] for i in range(r))]+=1
    c=Counter()
    for x,a in schur(transpose(tau),r).items():
        for y,b in e.items():
            c[tuple(u+v for u,v in zip(x,y))]+=a*b
    for theta in parts(sum(tau)+2*p,r,sum(tau)+2*p):
        S=sum(z*c[tuple(u+v for u,v in zip(theta,w))] for w,z in perms(r))
        assert S>=0
        yield theta,S


if __name__=="__main__":
    checks=pos=nr=full=directs=0
    for g,p in ((1,1),(2,0),(2,1),(2,2),(3,0),(3,1),(4,0)):
        ell=g+p
        for tau in partitions(g):
            sig=tuple(t+1 for t in tau)+(1,)*(ell-len(tau))
            visits=hits=0
            for r in range(1,min(3,g+2*p)+1):
                if ell+r>7: continue
                for theta,S in multiplicities(tau,p,r):
                    for d in (2,3):
                        e=g+d-p
                        a=ell+r+1
                        a+=(a+d)%2
                        c=a+d
                        if c-1-g<e: continue
                        value=mixed(a,1,1,(c-e,)+sig,theta)
                        assert value==S,(a,d,e,sig,theta,value,S)
                        checks+=1
                        visits+=1
                        nr+=len(tau)>1
                        hits+=S>0
                        pos+=S>0
                        full+=a==ell+r+1
                        if a<=4:
                            lam=tuple(c+i for i in theta)+(c,)*(a-ell-r-1)+tuple(c-j for j in sig[::-1])+(e,)
                            assert sum(lam)==a*(c-1)
                            assert S==direct(a,c-1,lam)
                            directs+=1
            print("g p tau",g,p,tau,"checks",visits,"positive",hits)
    print("mixed checks",checks,"nonhook",nr,"positive",pos,"minimum width",full,"direct",directs)
    count=0
    for g in range(1,6):
        p=r=g
        for tau in partitions(g):
            u=transpose(tau)+(0,)*(g-tau[0])
            theta=tuple(x+1+(p if i==0 else 0) for i,x in enumerate(u))
            assert dict(multiplicities(tau,p,r))[theta]==1
            count+=1
    print("maximal first degrees with p=g",count)
