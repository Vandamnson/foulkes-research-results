"""Bounds for the integral on 0 <= N theta <= 4."""
import sys
sys.path.insert(0,"../hook-coefficients")
from directed import Q, ceil, upper_root, inv_exp_up, inv_exp_down
from math import factorial

def lower(x,s):
    # cos or sinc, through the negative term of degree ten.
    return sum((-1)**i*x**(2*i)*Q//(Q**(2*i)*factorial(2*i+s))
               for i in range(6))

def compare():
    mesh=200
    values=[0,0,0]
    for j in range(mesh*10):
        a=j*Q//mesh
        b=a+Q//mesh
        for index,(s,c) in enumerate(((120,600),(280,938))):
            bound=ceil(16*b**3,100*Q**2)
            K=max(-upper_root(Q+ceil(s*s*b*b,10**4*Q)),
                  999*Q//1000-ceil(bound**2,2*Q)-ceil(4*b**4,100*Q**3))
            if K<0:
                values[index]+=K*inv_exp_up(c*a*a//(2000*Q))
            elif 10*j<17*mesh:
                values[index]+=K*inv_exp_down(ceil(155*b*b,200*Q))
        if 2*j<5*mesh:
            c=lower(ceil(b*62,100),0)
            t=lower(ceil(b*125,100),1)
            assert min(c,t)>=0
            values[2]+=999*a*a*c*c*t*inv_exp_down(ceil(115*b*b,200*Q))//(1000*Q**4)
        else:
            f=Q
            if 2*j<7*mesh:
                f=max(0,ceil(62*b,100)-157*Q//100,ceil(125*b,314)-Q)
            values[2]-=ceil(b*b*f*inv_exp_up(938*a*a//(2000*Q)),Q**2)
    for i,r in enumerate(values):
        bound=r//(Q*mesh)-18*inv_exp_up(30*Q)
        print(("tilted Z >= 2","tilted Z < 2","unit circle")[i],bound*1000//Q)
        assert bound>(20 if i<2 else 12)*Q//100

if __name__=="__main__": compare()
