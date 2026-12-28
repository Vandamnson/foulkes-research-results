"""Exceptional multipliers at the earlier layers and both one-parameter ranges."""
from collections import defaultdict
from functools import cache
from math import comb,lcm
import sys
from small import update,gaussian,at
sys.path.insert(0,'../common-roots')
from odd import diff,hw
from cluster import G,mul
sys.path.insert(0,'../hook-coefficients')
from narrow import roots,subset_counts
assert __debug__
roots=cache(roots)
CUT=160
LONG=420

@cache
def negative(X,Y,i):
    f=diff(X,Y,i)
    d=len(f)-1
    assert min(f)>=0
    assert min(hw(mul(G(1,1),f)).values(),default=0)>=0
    losses={}
    for e in range(d):
        bad={d+e-2*j:f[j-e-1]-f[j] for j in range(e+1,(d+e)//2+1) if f[j]<f[j-e-1]}
        if not bad:continue
        losses[e]=bad
        if e>=4:
            assert tuple(bad)==(0,)
            j=(d+e-2)//2
            assert f[j]-at(f,j-e-1)>=bad[0]
    return losses

def to_check():
    # Record only cases not already reduced to a scalar with 1<=X<=t and t>=5.
    out=defaultdict(set)
    for D in range(5,44,2):
        for X in range(2,D//2+1):
            Y=D-X
            for e in negative(X,Y,1):
                if not e:continue
                for t in range(max(e-1,2),e+2):
                    if t>=5 and X<=t and Y==X+1:continue
                    if D>=21 and Y>X+1:
                        assert X==3 and t in (2,3)
                    else:out[D,t,1].add(X)
    # Scalar exceptions of the last-multiplication test for i>1.
    for X,i in ((4,3),(5,3),(6,3),(6,5),(7,3),(7,5),
                *((X,X-1) for X in range(8,22,2))):
        for t in range(i+1,max(X,5)):
            out[2*X+1,t,i].add(X)
    return out

def fixed(D,t,i):
    # (j, sign, fixed multiplier) of E_j^(n+i) G(n,D+j-2)
    for j in range(t+3):
        if j in (0,1):
            yield j,(-1)**(t+2-j+i),mul(G(1,t+2-j),G(1,i if j==0 else 0))
        elif j>=i+2:
            yield j,(-1)**(t+2-j),mul(G(1,t+2-j),G(i,j-2-i))

def series(D,t,i,n=None):
    # In variable n (D fixed), or D (n fixed), compute B_h by
    # -[q^((sL+c-h)/2)] (1-q)^2 times the normalized product.
    for j,eps,P in fixed(D,t,i):
        if n is None:
            p=D+j-2
            slope=j+p
            c=j*(i-j)+len(P)+1
            I=tuple(range(i-j+1,i+1))+tuple(range(1,p+1))
            J=tuple(range(2,j+1))+tuple(range(2,p+1))
            if j:J+=(1,) # remove the remaining 1-q in the partial-fraction routine
        else:
            P=mul(P,G(j,n+i-j))
            slope=n
            c=n*(j-2)+len(P)+1
            I=tuple(range(j-1,n+j-1))
            J=tuple(range(2,n+1))
        yield -eps,P,slope,c,I,J

@cache
def const_coeff(J,m):
    if m<0:return 0
    assert m%2==0
    f=[1]+[0]*(m//2)
    if len(f)>1:f[1]=-1
    for j in J:
        for k in range(j,len(f)):f[k]+=f[k-j]
    return f[-1]

def certificate(D,t,i,H,n=None):
    start=CUT if n is None else LONG
    rows=list(series(D,t,i,n))
    deg=max(len(J)-2 for *_,J in rows)
    scale=lcm(*(roots(J)[2] for *_,J in rows))
    data=[]
    cost=0
    for sign,P,s,c,I,J in rows:
        p,e,q=roots(J)
        for j,row in enumerate(subset_counts(I)):
            m=s-2*j
            if m<0:
                assert m*start+c-2*min(row)<0
                continue
            counts=defaultdict(int)
            for a,num in row.items():
                for b,v in enumerate(P):counts[c-2*(a+b)]+=v*num
            a=sign*(-1)**j
            if not m:
                data.append((0,J,[(k,a*v)for k,v in counts.items()]))
                continue
            for k,v in counts.items():
                cap=H-m*start-k
                if cap>0:
                    cost+=v*(scale//q)*sum((abs(u)+w)*2**(deg-l)*cap**l
                                             for l,(u,w) in enumerate(zip(p,e)))
            moments=[sum(v*k**l for k,v in counts.items()) for l in range(len(p))]
            coeff=[(a*u-v)*2**(deg-l)*(scale//q) for l,(u,v) in enumerate(zip(p,e))]
            poly=[sum(comb(l,j)*moments[l-j]*coeff[l] for l in range(j,len(p))) for j in range(len(p))]
            data.append((m,None,poly))
    for h in range(2,H+1,2):
        result=[0]*(deg+1)
        for m,J,poly in data:
            if m==0:
                result[0]+=2**deg*scale*sum(v*const_coeff(J,k-h) for k,v in poly)
                continue
            x=m*start-h
            for j in range(len(poly)):
                result[j]+=m**j*sum(comb(l,j)*x**(l-j)*poly[l] for l in range(j,len(poly)))
        result[0]-=cost
        if min(result)<0:return h,[j for j,x in enumerate(result) if x<0]
    return True

def direct(D,t,i,n,H,xs):
    # Work at even ell. Only positions through H are needed for a successful
    # pairing test, but retain enough terms for direct multiplication as well.
    stop=max([H]+[(x+i)*(D-x-i) for x in xs])*2
    mu=[0]*(stop//2+1)
    for j,sgn,P in fixed(D,t,i):
        f=gaussian(n,D+j-2)
        for l in range(1,j+1):f=update(f,n+i-j+l,l)
        assert sum(f)==comb(n+D+j-2,n)*comb(n+i,j)
        assert (len(f)+len(P))%2==0
        start=(len(f)+len(P)-2)//2
        for e in range(len(mu)):
            mid=start-e
            if mid<0:break
            mu[e]+=sgn*sum(v*(at(f,mid-l)-at(f,mid-l-1)) for l,v in enumerate(P))
    assert min(mu)>=0
    if all(mu[l]>=mu[l-1] for l in range(1,H//2+1)):return 0
    for X in xs:
        T=diff(X,D-X,i)
        d=len(T)-1
        for u in range(0,d,2):
            val=0
            for l,v in enumerate(T):
                a=(u-d)//2+l
                if a>=0:val+=mu[a]*v
                else:val-=mu[-1-a]*v
            assert val>=0,(D,t,i,n,X,u,val)
    return 1

def scan():
    out=to_check()
    cases=checks=extra=0
    for (D,t,i),xs in sorted(out.items()):
        H=2+max(max(negative(x,D-x,i)) for x in xs)
        assert certificate(D,t,i,H) is True,(D,t,i,H)
        for n in range(t+6-i,CUT,2):
            extra+=direct(D,t,i,n,H,xs)
            checks+=1
        cases+=len(xs)
    print("fixed D profiles",len(out),"tests",cases,"points",checks,"direct products needed",extra)
    count=profiles=0
    for t in (2,3):
        for n in range(t+5,18,2):
            assert certificate(21,t,1,4,n) is True,(n,t)
            profiles+=1
        for n in range(t+5,91,2):
            for D in range(21,LONG if n<18 else 112-n,2):
                assert n<18 or n+D-2<110
                assert direct(D,t,1,n,4,[3])==0
                count+=1
    print("fixed n profiles",profiles,"additional points",count)

if __name__=='__main__':scan()
