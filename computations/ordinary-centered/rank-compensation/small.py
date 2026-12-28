"""Direct checks of the ordinary adjacent comparison by Weyl extraction."""
from math import comb
from itertools import product
import sys
sys.path.insert(0,"../root-contraction")
import involution
from cluster import hw,add

for a in range(4,12):
    bound=comb(comb(a+1+a-1,a+1)+a,a+1)
    involution.BITS=bound.bit_length()+4
    involution.B=1<<involution.BITS
    checks=one=total=0
    for u,v,w,f in product(range(a-1),repeat=4):
        if not u or u+v+w+f>a-2 or (v+f)%2:continue
        nu=(4,)*u+(3,)*v+(2,)*w+(1,)*f
        if sum(nu)+8>a*(a+1):continue
        left=involution.direct(a+1,a,nu)
        right=involution.direct(a,a+1,nu)
        diff=hw(add(left,right,-1))
        assert min(diff.values(),default=0)>=0,(a,nu)
        checks+=1
        one+=u==1
        total+=diff.get(0,0)
    print("a",a,"tails",checks,"of which u=1",one,"scalar gain",total)
    involution.coeff.cache_clear()
    involution.partial.cache_clear()
