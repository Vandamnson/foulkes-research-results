"""Parameter checks for the balanced two-sided examples, with no large traces."""
from decimal import Decimal, localcontext
from math import isqrt, log, log2
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ternary-pairs"))
from sizes import cube_root,ceilquot
assert __debug__


def check(n,nu):
    a=2**n
    r=2*cube_root(a)
    g=isqrt(isqrt(a**3))
    with localcontext() as ctx:
        ctx.prec=n+28
        l=Decimal(a).ln()
        M=int(a*a/l**nu)
        h=int(a/l.sqrt().sqrt())
    Q=4*a
    # Use the integer part of W in the grouping formula for this test.
    W=cube_root(M*Q)
    assert W**3<=M*Q<(W+1)**3
    assert a-3-2*h>0
    tail=M+Q+(a-1)*r
    assert a*a-tail>M+r and M>Q
    I=ceilquot(g*W,a*r)
    assert 1<=I<=g and I*r<=r+g*W//a and ceilquot(g,I)*W<=W+a*r
    assert I*(r-1)<W and h+h+I<=a+I-3
    assert a+I-h-(h+I)==a-2*h
    return h/W,2*h/a,(a*W/M)/((log2(M)-log2(W))*log(2)),Decimal(I)/W,Decimal(I*(r-1))/W


def main():
    for nu in (1,2):
        print('nu',nu)
        print('log2(a) h/W 2h/a (a/X)/log(X) final_imbalance/W final_size/W')
        for n in (64,128,256,512,1024,2048):
            print(n,*(f'{t:.6g}' for t in check(n,nu)))


if __name__=='__main__':
    main()
