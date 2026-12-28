"""Exact normalized bounds on N theta <= 4, using the arithmetic in directed.py."""
from fractions import Fraction as F
from math import factorial
from directed import Q,ceil,upper_root,lower_root,inv_exp_up,inv_exp_down,lam_high,lam_low

def series(u,sign):
    z=F(u,Q)
    a=sum(F(2*sign**k,factorial(2*k+4))*z**(2*k) for k in range(25))
    b=F(4,factorial(54))*z**50
    return (int((a-b)*Q),int((a+b)*Q)+1)

def ratio():
    R=[series(i*Q//20,1) for i in range(201)]
    T=[series(i*Q//20,-1) for i in range(81)]
    for i in range(200):
        z=i*Q//20
        Z=z+Q//20
        s=R[i][1]
        t=R[i+1][0]
        high=ceil(s*Q**3,Q**3+s*z*z)
        low=t*Q**3//(Q**3+t*Z*Z)
        for j in range(80):
            p=j*Q//20
            P=p+Q//20
            a=max(0,Q-ceil(P*P*(Q-T[j+1][0]*Q//R[i+1][1]),z*z+P*P))
            b=min(Q,Q-p*p*(Q-ceil(T[j][1]*Q,R[i][0]))//(Z*Z+p*p))
            x=a*low*p*p//Q**3
            y=ceil(b*high*P*P,Q**3)
            assert 0<=x<=y<Q
            u,v=0,ceil(Q*Q,Q-y)
            for k in reversed(range(32)):
                u=Q//(k+1)+x*u//Q
                v=ceil(Q,k+1)+ceil(y*v,Q)
            lhs=a*u//Q
            rhs=ceil(b*v,Q)
            assert lhs>=87*Q//100 and rhs<=1223*Q//1000
            if i<40:assert lhs>=99*Q//100
            if 3*j<8*20:assert lhs>=94*Q//100 and rhs<=109*Q//100
    print("normalized logarithmic bounds",200*80)

def t_low(z,c):
    if not z:return c*c//(12*Q)
    return (Q-lam_high(z*c//Q))*Q**2//(z*z)
def t_high(z,c):
    if not z:return ceil(c*c,12*Q)
    return ceil((Q-lam_low(ceil(z*c,Q)))*Q**2,z*z)

def variance():
    count=0
    for i in range(67):
        a=i*Q//100
        b=min(a+Q//100,ceil(2*Q,3))
        M=max(30*Q,401*a)
        vmax=min(ceil(Q,12),ceil(Q-a+ceil(a*a,3*Q)+3*Q//1000,12))
        pairs=[]
        for j in range(40):
            c=Q-ceil(b*(40-j),40)-ceil(2*j*Q,40*401)
            e=min(Q-a,ceil(b*(j+1),40)+ceil(2*(39-j)*Q,40*401))
            pairs.append((c,e))
        for h in range(ceil(48*Q,Q-b)):
            z=h*Q//8
            Z=z+Q//8
            r=sum(max(0,t_low(Z,c)-t_high(Z,e)) for c,e in pairs)
            r=r*(M-2*Q)//(40*M)
            assert r*M>45**2*Q**2//10000
            C=ceil(2*Q**5,(39*Q**2+z*z)*(23*Q**2+z*z))+14*Q//100000
            p=ceil(Z*C,Q)
            k=C
            if z:
                p=min(p,ceil(Q**4,3*z**3))
                k=min(k,ceil(Q**5,3*z**4))
            assert p*p*Q**4<=(16*Q//100)**2*r**3*M
            assert k*Q**3<=(3*Q//100)*r*r*M
            H=ceil(sum(t_high(z,e) for c,e in pairs),40)+ceil(2*Q*t_high(z,b),M)
            if z<2*Q:
                # The horizontal edges of the maximum principle estimate.
                J=759*r//100-2*vmax
                assert J*M>2*Q**2
                assert 2*M*r>=3*Q**2
                assert (2008*M*upper_root(ceil(M,12))*inv_exp_up(J*M//Q)
                        <3*12*Q**3)
            if z<3*Q:
                assert 100*H<=32*r
                if z>=Q:assert r*M*z*z>=Q**4
            else:assert r*M*z*z>=12*Q**4
            if z<10*Q:assert 10*H<=11*r
            else:assert 96*Q**5<=4*r*z**4
            count+=1
    print("normalized scale boxes",count)

def integral():
    # Positive contribution through w=1.7 only. Include the entire negative part.
    s=t=0
    for j in range(1000):
        a=j*Q//100
        b=a+Q//100
        phi=ceil(16*b**3,100*Q**2)
        K=max(-upper_root(Q+ceil(144*b*b,100*Q)),
              999*Q//1000-ceil(phi*phi,2*Q)-ceil(4*b**4,100*Q**3))
        if K>=0:
            if j<170:s+=K*inv_exp_down(ceil(155*b*b,200*Q))
        else:
            s+=K*inv_exp_up(3*a*a//(10*Q))
        if j<200:
            t+=(a*a//Q)*(Q-ceil(b*b,6*Q))*999*inv_exp_down(ceil(155*b*b,200*Q))//(1000*Q)
        if j>=300:
            t-=ceil(b*b,Q)*inv_exp_up(95*a*a//(200*Q))
    # w>=10, either negative tail is at most integral of w^2 exp(-.3 w^2).
    err=18*inv_exp_up(30*Q)
    # Bound w^2 by w^3/10 and integrate.
    s=s//(100*Q)-err
    t=t//(100*Q)-err
    print("tilted and untilted lower bounds in thousandths",s*1000//Q,t*1000//Q)
    assert min(s,t)>35*Q//100

if __name__=="__main__":
    ratio()
    variance()
    integral()
