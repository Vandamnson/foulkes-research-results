"""Construct exact labelled kernel vectors, then test the full identities on them."""
from fractions import Fraction
from itertools import product
from math import lcm
from identity import D,test,combine,swap
from ranks import powers
assert __debug__

def run(a,h):
    wt=tuple((a*a+h-i-1)//h for i in range(h))
    z=(0,)*h
    J=set(range(2,a+2))
    piv={}
    ker=[]
    for M in product(powers(h,a),repeat=a):
        if tuple(map(sum,zip(*M)))!=wt:continue
        vec={(z,z)+M:1}
        k=D(D(vec,0,J),1,J)
        while k:
            t=min(k)
            if t not in piv:
                piv[t]=k,vec
                break
            old,g=piv[t]
            b=Fraction(k[t],old[t])
            k=combine((1,k),(-b,old))
            vec=combine((1,vec),(-b,g))
        if not k:
            mult=lcm(*(c.denominator for c in vec.values()))
            f={s:int(c*mult) for s,c in vec.items()}
            assert test(f)==(1,0)
            ker.append(f)
    assert ker
    assert test(combine(*((i+1,f) for i,f in enumerate(ker))))==(1,0)
    alt=sum(all(swap(j,j+1,f)==combine((-1,f)) for j in range(2,a+1)) for f in ker)
    print('a',a,'weight',wt,'domain',len(piv)+len(ker),'rank',len(piv),
          'kernel',len(ker),'nonalternating basis vectors',len(ker)-alt,flush=True)
if __name__=='__main__':
    for a,h in [(2,2),(3,2),(3,3),(4,2)]:
        run(a,h)
