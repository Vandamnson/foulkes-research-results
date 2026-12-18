"""Skew and complementary couplings on concrete diagrams."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'fixed-block'))
from coefficients import centered,free,box
from functools import cache

@cache
def skew(beta,rho):
    # Fill each nonempty column with 1,2,... from its first skew cell.
    lengths=[sum(low<j<=hi for hi,low in zip(beta,rho)) for j in range(1,beta[0]+1)]
    return tuple(v for i in range(len(beta)) if (v:=sum(t>i for t in lengths)))

def bound(a,v):
    b=a+1
    lam=(b,b,v)
    beta=(b-8,b-8,v-8)
    assert min(beta)>=0
    prev=common=added=0
    hits=0
    best=0
    for rho in box(3,b-8):
        if rho[2]>beta[2] or sum(rho)<a-3:continue
        f=free(a-3,5,rho)
        if not f:continue
        if rho[0]<=beta[2]:
            old=tuple(x-y for x,y in zip(beta,reversed(rho)) if x>y)
            if centered(4,old):prev+=f
        tau=skew(beta,rho)
        if centered(4,tau):
            if rho[0]>beta[2]:added+=f
            else:common+=f
            best=max(best,f)
            hits+=1
    S=centered(a,lam)
    D=centered(b,lam)-S
    Z=centered(a,lam[1:])
    assert 0<=common+added<=D
    return a,b,v,S,D,Z,prev,common,added,common+added-Z,hits,best

if __name__=='__main__':
    assert free(18,5,(14,14,10))==373838
    assert free(18,5,(14,13,9))==213435
    assert skew((14,14,10),(14,13,9))==(2,)
    print('a b v S D Z previous overlap beyond sum-Z hits best')
    for a,v in [(19,14),(21,16),(21,18),(21,20),(23,18),(25,14),(25,16)]:
        print(*bound(a,v),flush=True)
