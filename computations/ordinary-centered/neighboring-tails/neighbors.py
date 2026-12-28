"""Direct extraction at twists 0,-1,-2 and a shift of the two top degrees."""
import sys
from functools import cache
from collections import Counter
sys.path.insert(0,"../hook-generators")
import residue

base=residue.factors
def factors(t,r,k):
    if t==-1:
        if r==1: yield (-1)**k,0,1
        else: yield (-1)**((r+1)*(k-1)),k,r-2
    else: yield from base(t,r,k)
residue.factors=factors

@cache
def site(t,mu,s):
    return Counter({z:x for (j,z),x in residue.schur(t,mu).items() if j==s})

def times(a,powers):
    out=Counter()
    for k,v in a.items():
        for j in powers:out[k+j]+=v
    return out

def genuine(p):
    return all(p[j]==p[-j] for j in p) and all(
        p[j]>=p[j+2] for j in range(max(p,default=-1)+1))

@cache
def top(mu,r):
    s=mu[0]+r
    a=site(-1,mu,s)
    b=site(0,mu,s)
    c=site(1,mu,s)
    assert not a,(mu,s)
    out=c.copy()
    out.subtract(times(b,range(-s,s+1,2)))
    return b,out

def examples():
    for v in range(1,5):
        for e in range(1,v+1):
            for w in (1,2):
                l=v+w
                for f in (max(1,e-w),max(1,e-w)+1):
                    yield (l+f,l,v,e)
    for theta in ((1,1,1),(2,1,1),(2,2,1),(1,1,1,1)):
        l=sum(theta)-1
        yield (l+sum(theta),l)+theta

if __name__=="__main__":
    tested=Counter()
    for mu in examples():
        m,l,*theta=mu
        assert m>=sum(theta)
        for r in range(2,sum(mu[1:])+1):
            b,c=top(mu,r)
            d,g=top((m+2,)+mu[1:],r)
            h,k=top((m+4,)+mu[1:],r)
            assert b==d==h
            val=times(g,(-2,2))
            add=c.copy()
            add.update(k)
            assert val==add,(mu,r,val,add)
            if len(mu)==4 or 2*(l-theta[0])>sum(theta)-theta[0]:
                assert all(map(genuine,(b,c,g,k,val))), (mu,r)
            tested[len(mu)]+=1
    print("fixed excesses by width",sorted(tested.items()))
