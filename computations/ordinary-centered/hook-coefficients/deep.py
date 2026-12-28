"""Auxiliary inequalities and integrations for s L >= 6. No floating point."""
from directed import Q,ceil,exp_down,exp_up,inv_exp_down,inv_exp_up,upper_root,lower_root
from directed import lam_low,lam_high,s2_upper,sin_low

def auxiliary():
    for k,s in ((99,165),(29,110)):
        assert sum(lam_low(i*s*Q//1000) for i in range(1,k+1))>=19*Q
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
            low=max(g*Q//(2*Q+u)-Q//20,178*Q//1000)-ceil(Q,38)
            low=1000*low*a*a//(1106*Q**2)
            val+=B*inv_exp_up(low)
    # w>=9: A>=.13 w^2, sqrt(1+.26^2 w^2) <= w.
    assert 178*38-1000>13*1106*38//100
    val=val//(100*Q)-ceil(100*inv_exp_up(13*81*Q//100),26)
    print("central lower bound in thousandths",val*1000//Q)
    assert val>Q//5

def far(p,q):
    L=(33*Q**2+10*p*Q)//(10*p*p)
    h=max(29,400-L)
    low=max(3,h-L)
    if 2*low>h:return 0
    n=h-low
    den=[0]+[s2_upper(q*j) for j in range(1,n+1)]
    a=p
    step=p//8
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
    return ceil(upper_root(ceil(66*Q**2,10*p)+2*Q)*exp_up(ceil(51*Q**2,10000*p))*val,Q**2)

def far_small():
    # Keep four fifths of A0, leaving one fifth for the prefactor.
    # On [1,2] use a mesh. Beyond 2 use powers u^-23, then u^-8.
    val=0
    for i in range(100,200):
        b=Q+ceil((i+1)**2*Q,10000)
        a=Q+(54*i*i*Q)//1000000
        val+=ceil(14*b*Q**11*Q,100*a**11*lower_root(a))
    val+=ceil(28*100**12*Q,54**12*20*2**20)
    val+=ceil(28*100**4*Q,43**4*5*20**5)
    # theta>=.3: exponent >=9, u<=3.142/s.
    val+=ceil(14*2*3142**3*13**9*Q,1000**3*200**6)
    print("small s upper bound in thousandths",ceil(val*1000,Q))
    assert val<Q//5

def main():
    auxiliary()
    center()
    far_small()
    p=Q//200
    peak=k=0
    while p<165*Q//1000:
        q=p*105//100
        peak=max(peak,far(p,q))
        p=q
        k+=1
    print("remaining intervals",k,"upper bound in thousandths",ceil(peak*1000,Q))
    assert peak<Q//5

if __name__=="__main__":main()
