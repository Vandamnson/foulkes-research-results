"""Auxiliary inequalities and integrations for s L >= 6. No floating point."""
import sys
sys.path.insert(0,"../hook-coefficients")
from directed import Q,ceil,exp_down,exp_up,inv_exp_down,inv_exp_up,upper_root,lower_root
from directed import lam_low,lam_high,s2_upper,sin_low

def auxiliary():
    assert sum(lam_low(i*80*Q//1000) for i in range(1,49))>=29*Q
    assert lam_low(Q)>92*Q//100 and lam_high(6*Q)<9*Q//100
    assert lam_low(Q//2)>97*Q//100 and lam_low(13*Q//100)>998*Q//1000
    val=0
    for i in range(1,801):
        z=i*Q//100
        l=lam_high(z-Q//100)
        assert l*z*z<=5*Q**3
        assert l*(6*l*Q+z*z)<=24*30*Q**3//100
        if i>600:assert l*(6*l*Q+z*z)<=24*14*Q**3//100
    for i in range(1,5001):
        z=i*Q//1000
        val+=lam_low(z)*max(0,Q-ceil(z*z,24*Q))**2
    assert val>=2070*Q**3
    assert exp_down(6*Q)>403*Q
    assert exp_down(34*Q//100)>140*Q//100 and exp_up(34*Q//100)<142*Q//100
    assert exp_up(14*Q//10)*Q < Q*Q+2*Q**3//(exp_up(Q//2)-Q)
    assert sin_low(15*Q//100,15*Q//100)>149*Q//1000
    print("auxiliary bounds passed")

def center():
    val=0
    for i in range(900):
        a=i*Q//100
        b=a+Q//100
        phi=ceil(18*b**3,100*Q**2)
        B=max(-upper_root(Q+ceil(26**2*b*b,10000*Q)),
              Q-ceil(phi*phi,2*Q)-ceil(26*b*min(Q,phi),100*Q)-4*Q//1000)
        if B>=0:
            assert b<=4*Q
            high=ceil(b*b,2*Q)+ceil(35*b**4,1000*Q**3)
            val+=B*inv_exp_down(high)
        else:
            u=min(Q,ceil(b*b,16*Q))
            g=max(57*Q//100,Q-ceil(3*u,4))
            low=max(g*Q//(2*Q+u)-52*Q//1000,177*Q//1000)-ceil(Q,58)
            low=1000*low*a*a//(1175*Q**2)
            val+=B*inv_exp_up(low)
    # w>=9: A>=.12 w^2, sqrt(1+.26^2 w^2) <= w.
    assert 177*58-1000>12*1175*58//100
    val=val//(100*Q)-ceil(100*inv_exp_up(12*81*Q//100),24)
    print("central lower bound in thousandths",val*1000//Q)
    assert val>Q//8

def far(p,q):
    h=48
    low=0
    n=h-low
    den=[0]+[s2_upper(q*j) for j in range(1,n+1)]
    a=p
    step=p//14
    val=0
    while a<31416*Q//10000:
        b=a+step
        r=[Q]
        for j in range(1,n+1):
            w=sin_low(j*a//2,ceil(j*b,2))
            r.append(r[-1]+(r[-1]*w*w)//(den[j]*Q))
        c=min(r[i]*r[h-i] for i in range(low,h//2+1))
        val+=ceil((p*p+b*b)*Q*step,(p**3)*lower_root(c//Q)//Q)
        a=b
    return ceil(upper_root(ceil(66*Q**2,10*p)+5*Q)*exp_up(ceil(51*Q**2,10000*p))*val,Q**2)

def far_small():
    # Four fifths of A0 for 32 terms through theta=.075.
    assert lam_low(16*Q//100)>997*Q//1000
    assert 8*(20*149-500)>130*149
    val=0
    for i in range(100,200):
        b=Q+ceil((i+1)**2*Q,10000)
        a=Q+(58*i*i*Q)//1000000
        val+=ceil(14*b*upper_root(b)*Q**11,100*a**12)
    # u >= 2, first region. Then use 10 terms up to .3, u >= 15.
    val+=ceil(42*100**12*Q,58**12*20*2**20)
    val+=ceil(42*100**4*Q,43**4*4*15**4)
    val+=ceil(14*2*3142**3*20**13*Q,3*1000**3*200**10)
    print("small s upper bound in thousandths",ceil(val*1000,Q))
    assert val<Q//8

def main():
    for x in range(1,25):
        f=[1]+[0]*600
        for j in (*range(2,x+1),*range(2,49-x)):
            for i in range(j,len(f)):f[i]+=f[i-j]
        for k in range(87,len(f)):
            assert f[k]>=sum(f[:k-86])
    d=[1]+[0]*600
    for i in range(2,601):
        for j in range(i,len(d)):d[j]+=d[j-i]
        if i<53:continue
        f=[x-(d[k-1] if k else 0) for k,x in enumerate(d)]
        p=list(map(abs,f))
        for j in range(131,len(d)):
            for k in range(600,j-1,-1):p[k]+=p[k-j]
        assert all(2*x>=p[k] for k,x in enumerate(f) if k!=1)
    print("through coefficient 600, both prefix types")
    auxiliary()
    center()
    far_small()
    p=Q//200
    peak=k=0
    while p<80*Q//1000:
        q=p*105//100 if p<80*Q//1000 else p*101//100
        peak=max(peak,far(p,q))
        p=q
        k+=1
    print("remaining intervals",k,"upper bound in thousandths",ceil(peak*1000,Q))
    assert peak<Q//8

if __name__=="__main__":main()
