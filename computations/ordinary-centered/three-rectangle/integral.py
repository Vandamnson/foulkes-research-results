"""Bounds on 0 <= N theta <= 4 with rational and directed arithmetic."""
import sys
sys.path.insert(0,"../hook-coefficients")
from directed import Q,ceil,upper_root,inv_exp_up,inv_exp_down
from math import factorial

def sinc(x):
    return sum((-1)**i*x**(2*i)*Q//(Q**(2*i)*factorial(2*i+1))
               for i in range(6))

def compare():
    mesh=200
    values=[0]*4
    for j in range(mesh*10):
        a=j*Q//mesh
        b=a+Q//mesh
        for index,(s,c,d,e) in enumerate(((120,600,16,17),(280,938,16,17),(30,600,23,13))):
            bound=ceil(d*b**3,100*Q**2)
            K=max(-upper_root(Q+ceil(s*s*b*b,10**4*Q)),
                  999*Q//1000-ceil(bound**2,2*Q)-ceil(4*b**4,100*Q**3))
            if K<0:
                values[index]+=K*inv_exp_up(c*a*a//(2000*Q))
            elif 10*j<e*mesh:
                values[index]+=K*inv_exp_down(ceil(155*b*b,200*Q))
        if j<4*mesh:
            t=sinc(ceil(b*62,100))
            assert t>0
            values[3]+=999*a*a*t*inv_exp_down(ceil(115*b*b,200*Q))//(1000*Q**2)
        elif j>=5*mesh:
            values[3]-=ceil(b*b*inv_exp_up(938*a*a//(2000*Q)),Q)
    for i,r in enumerate(values):
        bound=r//(Q*mesh)-18*inv_exp_up(30*Q)
        print(("tilted 2 <= Z < 3","tilted Z < 2","tilted Z >= 3","unit circle")[i],bound*1000//Q)
        assert bound>[20,20,34,79][i]*Q//100

if __name__=="__main__":compare()
