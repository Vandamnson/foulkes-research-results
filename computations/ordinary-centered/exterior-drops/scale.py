import sys
sys.path.insert(0,"../hook-coefficients")
from center import Q,ceil,t_high,t_low,upper_root,inv_exp_up
def variance():
    count=0
    for i in range(50):
        a=i*Q//100
        b=a+Q//100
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
            H=ceil(sum(t_high(z,e) for c,e in pairs),40)+ceil(Q*(t_high(z,b)+t_high(z,Q//2)),M)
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


if __name__=="__main__":variance()
