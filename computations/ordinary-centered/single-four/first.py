"""Ordinary computation at the first site count and several small inner degrees."""
from math import comb
import sys
sys.path.insert(0,"../root-contraction")
import involution
from cluster import G,add,mul

def test(v,w,f):
    nu=(4,)+(3,)*v+(2,)*w+(1,)*f
    s=len(nu)+2
    checks=0
    for c in sorted({3,4,s-1,s,s+1,s+2}):
        if not f:
            expected=mul(mul(G(1,v),G(w,s-1-w)),G(s,c-s+w-1))
        else:
            expected=add(mul(mul(G(1,2),G(3,v-1)),G(s,c-s+1)),
                         mul(mul(G(1,3),G(2,v)),G(s,c-s)))
        val=() if c*s<sum(nu)+8 else involution.direct(s,c,nu)
        assert not any(add(val,expected,-1)),(nu,c)
        checks+=1
    return checks

if __name__=="__main__":
    for s in range(4,10):
        b=comb(comb(2*s+1,s+2)+s-1,s)
        involution.BITS=b.bit_length()+5
        involution.B=1<<involution.BITS
        count=sum(test(v,s-v-3,0) for v in range(s-2))
        print(s,"sites",count+test(s-4,0,1),"checks")
        involution.coeff.cache_clear()
        involution.partial.cache_clear()
