"""Large tilt with a single prefix."""
import sys
sys.path.insert(0,"../hook-coefficients")
from directed import Q,ceil,exp_up,upper_root,lower_root,lam_low,s2_upper,sin_low

def far(p,q):
    L=(17*Q**2+10*p*Q)//(10*p*p)
    n=max(29,400-L)
    if n>L:return 0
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
        c=r[n]
        val+=ceil((p*p+b*b)*Q*step,(p**3)*lower_root(c)//Q)
        a=b
    return ceil(upper_root(ceil(66*Q**2,10*p)+2*Q)*exp_up(ceil(51*Q**2,10000*p))*val,Q**2)

def far_small():
    # Keep four fifths of A0, leaving one fifth for the prefactor.
    # On [1,2] use a mesh. Beyond 2 use powers u^-23, then u^-8.
    val=0
    for i in range(100,200):
        b=Q+ceil((i+1)**2*Q,10000)
        a=Q+(46*i*i*Q)//1000000
        val+=ceil(14*b*Q**11*Q,100*a**11*lower_root(a))
    val+=ceil(28*100**12*Q,46**12*20*2**20)
    val+=ceil(28*100**4*Q,43**4*5*20**5)
    # theta>=.3: exponent >=10, u<=3.142/s.
    val+=ceil(14*2*3142**3*15**10*Q,1000**3*200**7)
    print("small s upper bound in thousandths",ceil(val*1000,Q))
    assert val<Q//5

def main():
    assert lam_low(15*Q//100)>998*Q//1000
    assert 4*(59*149-1000)>10*20*149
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
