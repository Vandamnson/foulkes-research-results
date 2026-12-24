"""Arithmetic of the growing-rank losses and the costs of single labels."""
from fractions import Fraction as Q
from itertools import product
assert __debug__


def uniform():
    # Ignore powers of log Lambda. R=Lambda^r, k=Lambda^t.
    # The expressions are piecewise affine on the two sides of t=r/2 and r=1/10.
    values=[]
    for r in (Q(0),Q(1,10),Q(1,5),Q(2)):
        for t in sorted({Q(0),Q(1,10),min(Q(1,10),r/2)}):
            w=Q(3,20)-min(t/2,r/4)
            eps=min(r/2-Q(1,10),-Q(1,20))-Q(1,100)
            values.append((w+eps,w+r/6-t,Q(3,10)-Q(1,10)-t,
                           Q(3,10)+eps-Q(1,10),1-3*t))
    mins=[min(z) for z in zip(*values)]
    assert min(mins)>0
    print("minimum powers for w epsilon, w W/k, price support, correction support, division")
    print(" ".join(map(str,mins)))


def charges():
    # A nonempty high list already includes the loss from the possible multiset shift.
    n=0
    for eps,W,q,s0,hi,extra,v,di in product(
            (Q(1,4),Q(1,1000),Q(1,10**6)),(100,2000),(0,1,5,10**6),
            (0,2,4,10**4),(0,1,4),(0,1,23),(0,1,4),(0,1,10**6)):
        if v>hi or (not hi and (di or extra)):
            continue
        t2=eps/100
        for marked in range(hi-v+1):
            # Charge every marked site one letter even if it is a multiset type.
            D=eps*q+extra+s0+hi*Q(W)+Q(di)
            b=2*(q+extra+s0)+marked
            before=(eps-t2)*q+extra+s0-v+(Q(W,20)*hi
                     -t2*(marked+extra)+Q(di,2000))
            assert before>=D/4000
            assert eps*b<=3*D
            assert before-eps*b/10**5>=D/8000
            n+=1
    print("scalar and high mark charge inequalities",n)


if __name__=="__main__":
    uniform()
    charges()
