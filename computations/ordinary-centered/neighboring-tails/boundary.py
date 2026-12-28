"""Show an actual defect of the proposed free-series inversion one step too far."""
import sys
sys.path.insert(0,"../root-contraction")
from involution import direct
from full import clean
from cluster import add, wedge, mul, hw
from functools import cache

nu=(6,2,2,1,1,1)
L=len(nu)+2

@cache
def K(n,c):
    return clean(direct(n,c,nu))

@cache
def P(s,c):
    out=()
    for j in range(min(s-L,c+1)+1):
        v=mul(wedge(c,j),K(s-j,c))
        if v:out=add(out,v,(-1)**j)
    return clean(out)

def test():
    for s in range(L,L+3):
        for g in range(2,s+2):
            out=()
            for i in range(min(s+1,g-2)+1):
                v=mul(wedge(s,i),P(s,g-i))
                if v:out=add(out,v,(-1)**i)
            bad={j:v for j,v in hw(out).items() if v<0}
            if bad or (g>s and any(out)):
                assert (s,g,bad,sum(out))==(8,6,{15:-1},852)
                print(nu,"first defect at site and degree",s,g)
                print("negative multiplicities",bad,"dimension",sum(out))
                return
    raise AssertionError
test()

# Independently extract untruncated centered coefficients. The alphabet is
# the set of all monomials of degree at least two. Logarithmic derivative
# in total degree, then the Weyl denominator using subset expansion.
from itertools import product
from math import comb
from cluster import parts

@cache
def mono(tau):
    tau=tuple(filter(None,tau))
    if not tau:return 1
    total=0
    for u in product(*(range(i+1) for i in tau)):
        d=sum(u)
        if d<2:continue
        for k in range(1,1+min(i//j for i,j in zip(tau,u) if j)):
            a=tuple(sorted((i-k*j for i,j in zip(tau,u) if i!=k*j),reverse=True))
            total+=d*mono(a)
    assert total%sum(tau)==0
    return total//sum(tau)

def centered(tau):
    @cache
    def rec(seq,used):
        i=len(seq)
        if i==len(tau): return mono(seq)
        a=0
        for j in range(max(0,i-tau[i]),len(tau)):
            if used&(1<<j):continue
            v=tau[i]-i+j
            a+=(-1)**((used>>(j+1)).bit_count())*rec(tuple(sorted(seq+(v,),reverse=True)),used|(1<<j))
        return a
    return rec((),0)

def price(v,w):
    ans=0
    degree=2
    while w:
        k=min(w,comb(v+degree-1,degree))
        w-=k
        ans+=k*degree
        degree+=1
    return ans

def checks():
    tested=0
    for n in range(1,12):
        for tau in parts(n):
            w=tau.count(1)
            v=len(tau)-w
            val=centered(tau)
            assert val>=0
            if not v:assert not val
            elif val:
                if tau[0]<=3:assert w==0 and tau.count(3)<=1
                assert sum(tau)-2*v-w>=price(v,w)
            tested+=1
    print("centered restrictions",tested)
    print("hook values with two ones",[(k,centered((k,1,1))) for k in range(4,10)])
    print("excluded shuffle at width six",centered((5,5,2,2,1,1,1)))
checks()
