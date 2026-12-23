"""Integer and rational arithmetic for the estimates, thresholds, and examples."""
from fractions import Fraction as Q
from math import factorial


def endpoint():
    y = 1800
    # Bound exp(1) using the series through 6, then a geometric tail.
    partial = sum(Q(1,factorial(i)) for i in range(7))
    lo, hi = Q(271,100),Q(272,100)
    assert lo < partial and partial + Q(8,7*factorial(7)) < hi
    C = hi**280
    lhs = 8*(86*C*y+4)+10**4*(3*C*y)**6
    assert 25*lhs < lo**y
    assert lo**(y//2)-2 > 4*C*y*y
    assert 26*C*y < lo**y
    print('odd log threshold, lower integer safety factor in the gap bound:',
          y, (lo**y)//(25*lhs))


def finite():
    cnt = 0
    for d in (2,3,4,5,6,11,51,101,1001,10001):
        for w in (0,1,2,d,d*d,10**5,10**9,10**100):
            b = 8*w+10**4*d**6
            for h in {0, w//2, w}:
                v = w-h
                e = d+h-v
                if e<0:
                    continue
                m = max(2*((h+1)//2), d*(d-1))
                b0 = 3*w+m
                assert m%2==0 and m>=h and b0<=4*w+d**2
                assert b-b0>=d*(d-1)
                # Squaring both nonnegative sides bounds the projection loss.
                assert b>b0+2*w and (b-b0-2*w)**2 > 225*d**6*b
                u = 2*v
                assert u+e == w+d and 2*u+e+d<=2*w+3*d
                assert 9*d+8*d**3+3*d <= 15*d**3
                assert 4*u*(d-1)+6*d*d*u <= 16*b*d*d
                cnt += 1
    print('integer boundary checks, including both choices of m:', cnt)


def example(q):
    b = (1<<q)+1
    a = b-q
    d = q+1
    s = b//40
    h = 2*s
    v = h+d
    w = h+v
    assert (b+1+v)+(a-3)*(b+1)+(b+1-h)==a*b
    M = (1+v)+(a-3)
    assert M==b-1+2*s and 50*M>51*b
    assert d%2==0 and 0<b+1-h<=b+1
    assert s+d//2+3*w<=a
    old_lower = 32*(w+d*(v+h))
    now = 8*w+10**4*d**6
    assert now<=b<old_lower
    print('gap, new threshold and old lower bound per million of b:',
          q, now*10**6//b, old_lower*10**6//b)


if __name__=='__main__':
    endpoint()
    finite()
    for q in (51,61,101,1001,10001,100001):
        example(q)
