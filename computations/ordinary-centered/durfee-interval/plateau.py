"""Threshold from sorted prices, primal projection, and ordinary coefficients."""
from collections import Counter
from math import comb,ceil
from fractions import Fraction as Q
from packing import primal,dual_forms
from shell import multiplicity
assert __debug__


def verify(H,m,q,stats):
    if m:
        low=primal(H,m,q)+1
        start=1+max(x-p*m*(q-1) for x,p in dual_forms(H,m) if 1<=p<=H-1)
    else:
        low=start=Q(comb(H,2)+1)
    assert max(low,q)==max(start,q)
    stats["thresholds"]+=1
    stats["nonintegral"]+=int(start.denominator>1)
    stats["clipped by ordering"]+=int(start<q)
    if m*(q-1)+H-2>11:
        return
    for a in range(H,H+3):
        r=a-H+1
        for B in range(max(q,ceil(start)-2),ceil(start)+r+1):
            mu=(B,)+(q,)*m+(1,)*(H-2-m)
            for b in (a+1,a+2):
                if sum(mu)+B>a*b:
                    continue
                s=multiplicity(mu,a,b)
                t=multiplicity(mu,b,a)
                if B<start:
                    assert s==t==0
                    stats["below"]+=1
                elif B<start+r:
                    assert s==t
                    stats["equal interval"]+=1
                    stats["nonzero equal"]+=int(s>0)
                elif B==start+r:
                    assert t>=s
                    stats["right endpoint"]+=1
                    stats["strict at endpoint"]+=int(t>s)


if __name__=="__main__":
    stats=Counter()
    for H in range(2,9):
        verify(H,0,1,stats)
        for m in range(1,H-1):
            for q in range(2,7):
                verify(H,m,q,stats)
    assert len(stats)==8 and min(stats.values())>0
    for k,v in sorted(stats.items()):
        print(k,v)
