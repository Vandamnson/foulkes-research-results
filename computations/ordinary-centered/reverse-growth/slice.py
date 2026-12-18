"""Exact dimensions of the two finite spaces by diagonal weights and permutation traces."""
from collections import Counter
from functools import cache
from itertools import permutations,product
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed,perms,monomials
assert __debug__


def add(a,b,t=1):
    return tuple(x+t*y for x,y in zip(a,b))


def cycles(weights,pi):
    s=set(weights)
    out=[]
    while s:
        z=min(s)
        w=z
        total=(0,)*len(pi)
        while w in s:
            total=add(total,w)
            s.remove(w)
            w=tuple(w[i] for i in pi)
        assert w==z
        out.append(total)
    return out


@cache
def complete(pi,k):
    if k<0: return ()
    return tuple((z,1) for z in monomials(k,len(pi)) if all(z[i]==z[h] for i,h in enumerate(pi)))


@cache
def tensor(pi,delta):
    # Jacobi-Trudi for the tensor factor. The trace on a symmetric
    # power times a diagonal weight counts fixed words up to order.
    t=Counter()
    for s,sgn in perms(len(delta)):
        for terms in product(*(complete(pi,k+j) for k,j in zip(delta,s))):
            w=tuple(map(sum,zip(*(z for z,p in terms)))) if terms else (0,)*len(pi)
            t[w]+=sgn
    return tuple((w,p) for w,p in t.items() if p)


def free(r,u,v):
    if r+v-u<0: return []
    out=[]
    for w in monomials(r+v-u,r):
        selected=((u,v)==(1,0) and max(w)<=1 or
                  (u,v)==(0,1) and min(w)>=1 or
                  (u,v)==(1,1) and min(w)==max(w)==1)
        if not selected: out.append(w)
    return out


def good(w):
    if len(w)==3: return len(set(i%3 for i in w))==1
    return min(w)==max(w)


@cache
def fixed(pi,z,y):
    r=len(pi)
    limit=z+y
    t=Counter({((0,)*len(limit),(0,)*r):1})
    for v in product(*(range(k+1) for k in limit)):
        if not any(v): continue
        i,j=sum(v[:len(z)]),sum(v[len(z):])
        for w in cycles(free(r,i,j),pi):
            # For a permutation cycle of generators the chosen
            # multiplicities must all agree. Include zero core degree.
            n=sum(w)//(r+j-i) if r+j-i else 1
            for (a,b),cnt in list(t.items()):
                m=min((x-h)//(l*n) for x,h,l in zip(limit,a,v) if l)
                for k in range(1,m+1):
                    t[add(a,v,n*k),add(b,w,k)]+=cnt
    return tuple((b,v) for (a,b),v in t.items() if a==limit)


@cache
def dim(r,theta,alpha,delta):
    value=0
    for pi in permutations(range(r)):
        for iu,s in perms(len(theta)):
            for iv,t in perms(len(alpha)):
                z,y=add(theta,iu),add(alpha,iv)
                if min(z+y+(0,))<0: continue
                for w,count in fixed(pi,z,y):
                    for v,m in tensor(pi,delta):
                        if good(add(w,v)): value+=s*t*count*m
    assert value>=0 and value%factorial(r)==0
    return value//factorial(r)


def parts(n,r,ma=999):
    if n==0: yield ()
    elif r:
        for j in range(min(ma,n),0,-1):
            for w in parts(n-j,r-1,j): yield (j,)+w


def cases():
    for j,d in [(1,2),(1,3),(2,3)]:
        count=pos=strict=empty=0
        for h in range(4):
            for m in range(min(5-h,j*d+h)+1):
                for theta in parts(h,2):
                    for alpha in parts(m,2):
                        for delta in parts(j*d+h-m,j):
                            s=dim(j,theta,alpha,delta)
                            t=dim(d,theta,alpha,delta)
                            assert 0<=s<=t,(j,d,theta,alpha,delta,s,t)
                            count+=1
                            pos+=s>0
                            empty+=not delta and s>0
                            strict+=s<t
        print('j,d:',(j,d),'pairs:',count,'positive:',pos,'strict:',strict,'positive empty delta:',empty)


if __name__=='__main__':
    cases()
