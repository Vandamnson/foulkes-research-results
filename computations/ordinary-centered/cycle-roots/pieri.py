"""Root-marked logarithm, direct character extraction and a separate Pieri computation."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import chi, classes
from cluster import parts
assert __debug__

# First color has no ordinary singleton. Second color is small.
G=[((2,),(),Q(1,140)),((),(1,1),Q(-1,230)),((2,),(1,),Q(1,1800)),
   ((1,),(1,),Q(-1,800)),((3,),(),Q(-1,500)),((),(2,),Q(1,160))]
# Each list has an elementary and an inverse factor. One pair of centers coincides.
C=((9,9),(8,10))


@cache
def dim(x):
    return Q(chi(x,(1,)*sum(x)),fac(sum(x)))


@cache
def blocks(d,e):
    b={((),()):Q(1)}
    for r,s,g in G:
        q=Counter()
        for (u,v),w in b.items():
            for h in range(d+e+1):
                m=u+h*r
                n=v+h*s
                if sum(m)>d or sum(n)>e:
                    break
                q[tuple(sorted(m)),tuple(sorted(n))]+=w*g**h/fac(h)
        b=q
    return b


@cache
def roots(d,i):
    a,b=C[i]
    return [(p,prod(-Q(1,a**j)+Q((-1)**j,b**j) for j in p)/Q(z))
            for k in range(d+1) for p,z in classes(k)]


@cache
def trace(x,p,u):
    k=sum(x)-sum(p)-sum(u)
    return Q(chi(x,p+u+(1,)*k),fac(k))


@cache
def direct(x,y,with_roots):
    d,e=sum(x),sum(y)
    r=Counter()
    for (u,v),w in blocks(d,e).items():
        l=sum(u)+sum(v)
        for p,a in roots((d-sum(u))*with_roots,0):
            for q,b in roots((e-sum(v))*with_roots,1):
                r[l,sum(p)+sum(q)]+=w*a*b*trace(x,p,u)*trace(y,q,v)
    return r


@cache
def strips(x,i):
    steps={x:Q(1)}
    for t,c in enumerate(C[i]):
        next_steps=Counter()
        for y,v in steps.items():
            for m in range(sum(y)+1):
                for z in parts(m):
                    if len(z)>len(y):
                        continue
                    zp=z+(0,)*(len(y)-len(z))
                    if not all(a>=b for a,b in zip(y,zp)):
                        continue
                    if t==0:
                        if not all(a<=b+1 for a,b in zip(y,zp)):
                            continue
                    elif not all(a>=b for a,b in zip(zp,y[1:])):
                        continue
                    assert sum(y)-m <= (len(y) if t==0 else max(y,default=0))
                    next_steps[z]+=v*Q(-1,c)**(sum(y)-m)
        steps=next_steps
    return steps


def from_strips(x,y):
    out=Counter()
    for u,a in strips(x,0).items():
        for v,b in strips(y,1).items():
            h=sum(x)+sum(y)-sum(u)-sum(v)
            for (l,j),g in direct(u,v,False).items():
                assert not j
                out[l,h]+=a*b*g
    return out


def zlog(r,K):
    # Solve F * z d_z log F = z d_z F, including terms beyond support.
    result=Counter()
    for n in range(1,K+1):
        for j in range(1,n+1):
            i=n-j
            v=j*r[i,j]
            for (u,w),g in r.items():
                if 0<u+w and u<=i and w<j:
                    v-=g*(j-w)*result[i-u,j-w]
            result[i,j]=v/(j*r[0,0])
    return result


def multiply(f,g,k):
    h=Counter()
    for (i,j),v in f.items():
        for (m,n),w in g.items():
            if i+j+m+n<=k:
                h[i+m,j+n]+=v*w
    return h


def check():
    cnt=Counter()
    for d,e in product(range(6),repeat=2):
        for x,y in product(parts(d),parts(e)):
            a=direct(x,y,True)
            b=from_strips(x,y)
            assert a[0,0]==dim(x)*dim(y)
            assert all(a[k]==b[k] for k in a.keys()|b.keys())
            cnt["Pieri vs power sums"]+=1
            cnt["two nonempty shapes"]+=bool(x and y)
            cnt["nonzero mixed terms"]+=sum(i*j>0 and w!=0 for (i,j),w in a.items())
            if not (d+e):
                continue
            K=7
            h=zlog(a,K)
            est=Counter({(0,0):Q(1)})
            cur=est.copy()
            for m in range(1,K+1):
                cur=multiply(cur,h,K)
                for k,v in cur.items():
                    est[k]+=v/fac(m)
            result=multiply(est,direct(x,y,False),K)
            for n in range(K+1):
                for i in range(n+1):
                    assert result[i,n-i]==a[i,n-i]
                    cnt["reconstructed Taylor coefficients"]+=1
                    cnt["zero checks beyond degree"]+=n>d+e
            cnt["nonzero positive-degree logs"]+=sum(v!=0 for v in h.values())
    for k,v in cnt.items():
        assert v>0
        print(k,v)


if __name__=="__main__":
    check()
