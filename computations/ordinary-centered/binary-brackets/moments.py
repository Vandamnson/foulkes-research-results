"""Expand the translated powers. Check both derivatives on the mode algebra."""
from fractions import Fraction
from collections import defaultdict
from math import factorial, prod
assert __debug__


def compositions(n,d):
    if d==1:
        yield (n,)
        return
    for i in range(n+1):
        for rest in compositions(n-i,d-1):
            yield (i,)+rest


def multinomial(n,t):
    return factorial(n)//prod(map(factorial,t))


def trial(D,t,s):
    d=2+t%2
    m=t+d*D-s
    weights=(1,-1) if d==2 else (2,-1,-1)
    poly=defaultdict(Fraction)
    for a in compositions(m,d):
        for b in compositions(s,d):
            slots=tuple(sorted((i,j,i+j-D) for i,j in zip(a,b)))
            if min(row[2] for row in slots)<0: continue
            val=multinomial(m,a)*multinomial(s,b)*prod(
                w**(i+j) for w,i,j in zip(weights,a,b))
            poly[slots]+=Fraction(val,prod(factorial(l) for _,_,l in slots))
    for r in (0,1):
        diff=defaultdict(Fraction)
        for slots,coefficient in poly.items():
            for index,row in enumerate(slots):
                if not row[r]*row[2]: continue
                term=tuple(n-int(j in (r,2)) for j,n in enumerate(row))
                key=tuple(sorted(slots[:index]+slots[index+1:]+(term,)))
                diff[key]+=coefficient*row[r]*row[2]
        assert not any(diff.values()),(D,t,s,r)
    marked=tuple(sorted([(D,0,0)]*(d-1)+[(D+t-s,s,t)]))
    lead=poly[marked]
    assert lead
    for slots,val in poly.items():
        if val and sum(l>0 for _,_,l in slots)==1 and all(
                l or not j for _,j,l in slots):
            assert slots==marked
    return len(poly),lead


if __name__=='__main__':
    for D in (1,2):
        cases=terms=0
        for t in range(2,13):
            for s in range(t+2):
                size,lead=trial(D,t,s)
                cases+=1
                terms+=size
                if t in (2,3,7,12) and s==t+1:
                    print("D t s",D,t,s,"leading coefficient",lead)
        print("D",D,"cases",cases,"terms",terms,"two zero derivatives per case")
