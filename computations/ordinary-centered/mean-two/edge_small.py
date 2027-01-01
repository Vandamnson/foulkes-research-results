"""Exact ordinary scalar checks at the short tail boundary."""
from math import comb
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else "../root-contraction")
assert __debug__
import involution
from cluster import hw,add

def shapes(m,t):
    if not m:
        yield ()
        return
    for h in range(min(m,t),0,-1):
        for pt in shapes(m-h,h):
            yield (h,)+pt

def nu_of(rho):
    return tuple(t+1 for t in rho)+(1,)*(sum(rho)-len(rho))

for m in range(4,9):
    for a in range(m+3,2*m+2):
        bound=comb(comb(a+1+m+1,a+1)+a,a+1)
        involution.BITS=bound.bit_length()+4
        involution.B=1<<involution.BITS
        vals=[]
        for rho in shapes(m,m):
            if rho[0]<4:continue
            nu=nu_of(rho)
            left=involution.direct(a+1,a,nu)
            right=involution.direct(a,a+1,nu)
            diff=hw(add(left,right,-1))
            assert min(diff.values(),default=0)>=0,(a,nu)
            vals.append(diff.get(0,0))
        print("m",m,"a",a,"tails",len(vals),"minimum scalar gain",min(vals),flush=True)
        involution.coeff.cache_clear()
        involution.partial.cache_clear()
