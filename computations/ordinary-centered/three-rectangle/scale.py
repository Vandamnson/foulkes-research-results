"""Scale and central estimates for the rational bracket products."""
import sys
sys.path.insert(0,"../hook-coefficients")
from center import t_low,t_high
from directed import Q,ceil,upper_root,lower_root,inv_exp_up,inv_exp_down
def variance():
    count=0
    for i in range(135):
        a=i*Q//200
        b=min(a+Q//200,673*Q//1000)
        M=max(52*Q,260*a)
        vmax=min(ceil(Q,12),ceil(Q-a+ceil(a*a,3*Q)+5*Q//1000,12))
        assert Q-a+ceil(a*a,3*Q)+5*Q//1000<=Q or a<=Q//200
        K=96
        pairs=[(Q-ceil(b*j,K),min(Q-a,ceil(b*j,K)+ceil(Q,260))) for j in range(1,K+1)]
        for h in range(ceil(96*Q,Q-b)):
            z=h*Q//16
            Z=z+Q//16
            r=sum(t_low(Z,c) for c,e in pairs)//K
            H=ceil(sum(t_high(z,e) for c,e in pairs),K)+ceil(5*Q*t_high(z,Q),M)
            r-=H
            extra=ceil(5*Q*t_high(z,Q),M)
            if z<10*Q:
                assert 220*H+133*extra<=270*r,(i,h,(220*H+133*extra)/r)
                assert 283*H+70*extra<=327*r
            if z<2*Q:
                assert 100*H+133*extra<=52*r,(i,h,(100*H+133*extra)/r)
                assert 100*r>=48*vmax
                if z<Q:assert 100*r>=58*vmax
            assert r*M>33**2*Q**2//10000
            P=Q+ceil(Q**2,M)
            C=ceil(2*Q**5,(39*Q**2+z*z)*(23*Q**2+z*z))+14*Q//100000
            p=ceil(Z*C,Q)
            k=C
            if z:
                p=min(p,ceil(Q**4,3*z**3))
                k=min(k,ceil(Q**5,3*z**4))
            assert p*p*P*P*Q**2<=((16 if z<3*Q else 23)*Q//100)**2*r**3*M
            assert k*P*Q**2<=((30 if z<3*Q else 36)*Q//1000)*r*r*M
            if z<2*Q:
                J=750*r//100-2*vmax
                assert J*M>2*Q**2 and r*M>2*Q**2
                assert (402*M*upper_root(ceil(M,12))*inv_exp_up(J*M//Q)
                        <12*Q**3//32),(i,h)
                horiz=ceil(M*Q,max(a,Q//20))
                assert (20*M*upper_root(ceil(M,12))*inv_exp_up(J*M//Q)*horiz
                        <12*Q**4*23//100),(i,h)
                if not z:
                    assert 100*r*M>=265*Q**2
                    assert 100*r>=68*vmax
            if z<3*Q:
                assert 100*H<=40*r and r*M>49**2*Q**2//10000,(i,h)
                if z>=Q:assert r*M*z*z>=Q**4
            else:assert r*M*z*z>=12*Q**4
            if z<10*Q:assert 10*H<=11*r,(i,h,10*H/r)
            else:assert 96*P*Q**4<=4*r*z**4
            count+=1
    print("scale boxes",count)
if __name__=="__main__":
    variance()
