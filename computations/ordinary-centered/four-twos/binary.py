"""Small binary representation ring utilities. Lists descend by two."""
import sys
from functools import cache
from itertools import combinations, permutations
from collections import Counter
from math import comb

sys.path.insert(0,"../root-contraction")
from cluster import G, add, mul, hw

def B(j):
    return ((1 if j>0 else -1),)*abs(j)

def E(n,j):
    return G(j,n-j)

def prod(*args):
    r=(1,)
    for a in args:r=mul(r,a)
    return r

def combine(items):
    r=()
    for t,n in items:r=add(r,t,n)
    return r

@cache
def D(n,x,y,h):
    return add(mul(G(n+x,y),G(n,x+h)),mul(G(n+y,x),G(n,y+h)),-1)

def T(i,x,y):
    return add(E(x+y,x+i),E(x+y,x-i),-1)

def weights(v):
    return {len(v)-1-2*i:x for i,x in enumerate(v) if x}

def check(v):
    assert min(hw(v).values(),default=0)>=0,hw(v)

def differences(values):
    """Initial forward differences in each variable on a rectangular grid."""
    for axis in range(len(next(iter(values)))):
        values={m:sum(comb(m[axis],t)*(-1)**(m[axis]-t)*values[m[:axis]+(t,)+m[axis+1:]]
                      for t in range(m[axis]+1)) for m in values}
    return values

def R(M,w,h,second):
    if not -2<=h<=w:return ()
    if second:
        Q=add(prod(B(w+2),E(M+2,h+2)),prod(B(2*M+w+2-2*h),E(M,h)),-1)
    else:
        Q=prod(B(w-h-1),E(M,h+2))
        if h>w-2:return ()
    return mul(B((-1)**(w-h)),Q)

if __name__=="__main__":
    # Check the cancellation of the two alternating tails, coefficient by coefficient.
    for r in range(2,19):
        for w in range(1,16):
            M=r+w+3
            for h in range(-2,w+3):
                a=add(R(M,w+2,h,False),mul(B(2),R(M,w+1,h,False)))
                z=prod(B((-1)**(w-h)),B(h-w+1),E(M,h+2)) if h<=w else ()
                assert not any(add(a,z,-1)),(r,w,h)
                b=add(R(M,w+2,h,True),mul(B(2),R(M,w+1,h,True)))
                if h==w+2:z=prod(B(r+2),E(M,r))
                elif h==w+1:z=prod(B(w+2),E(M,r))
                else:z=mul(B(-1),R(M,w,h,True))
                assert not any(add(b,z,-1)),(r,w,h)
    print("two alternating tails, 2 <= r <= 18 and 1 <= w <= 15")
