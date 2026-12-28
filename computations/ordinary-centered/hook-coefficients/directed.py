"""Directed elementary bounds. All inputs and outputs are integers in units 1/Q."""
from math import isqrt
Q=10**15
def ceil(a,b):return -((-a)//b)
def upper_root(x):return isqrt(x*Q)+1
def lower_root(x):return isqrt(x*Q)
def exp_down(x):
    # For x>=0. Truncate at degree 12 on [0,1]. Round down.
    assert x>=0
    shift=max(0,x.bit_length()-Q.bit_length()+1)
    a=x>>shift
    assert a<=Q
    y=Q
    for i in range(12,0,-1):y=Q+y*a//(i*Q)
    for _ in range(shift):y=y*y//Q
    return y
def exp_up(x):
    # exp(a) <= sum_{k<12} a^k/k! + 2 a^12/12!, for 0<=a<=1.
    assert x>=0
    shift=max(0,x.bit_length()-Q.bit_length()+1)
    a=ceil(x,1<<shift)
    assert a<=Q
    y=2*Q
    for i in range(12,0,-1):y=Q+ceil(y*a,i*Q)
    for _ in range(shift):y=ceil(y*y,Q)
    return y
def inv_exp_up(x):return ceil(Q*Q,exp_down(x))
def inv_exp_down(x):return Q*Q//exp_up(x)
def s2_upper(z):return ceil(exp_up(z)+inv_exp_up(z)-2*Q,4)
def lam_low(z):
    if not z:return Q
    return z*z//(4*s2_upper(z))
def lam_high(z):
    if not z:return Q
    den=exp_down(z)+inv_exp_down(z)-2*Q
    return min(Q,ceil(z*z,den)) if den>0 else Q
def sin_low(a,b):
    # Lower bound for |sin(z)| on [a,b], using 3.14159<pi<3.14160.
    n=a//(314160*Q//100000)
    v=max(0,min(a-n*(314160*Q//100000),(n+1)*(314159*Q//100000)-b))
    return v-ceil(v**3,6*Q*Q)
