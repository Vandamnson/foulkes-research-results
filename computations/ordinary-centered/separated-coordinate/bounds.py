"""Integer probes of the proof's simultaneous inequalities, with a = B^(2000*s)."""
from math import isqrt

def check(B,k,s):
    power=lambda t:B**(20*t*s)   # a^(t/100)
    a=power(100)
    assert B>=4096 and 1<=k<=B
    R,L,W=B**90,B**30,32*k
    H,q=power(82),power(24)
    A=H//(4*R)
    E=2*((H+2)//2)
    u=a//B**110
    charge=(k+1)*E+2*((u+1)//2)
    assert (k+1)*a*B+a*u<=a*a-4*a
    assert charge<=2*u and A+1+2*R*(A+1)<=H and 4*k*B<=A
    assert E>H and W<=L and R==L**3 and R+L+W<2*R
    assert (R+L+W)*(R-L)<=R*(R+4*L)
    assert a//B**6-(k+1)-q>=a//(2*B**6)
    d=a//(2*B**6)
    M=a*B**2
    h=M//(A+1)
    assert h<=8*B**2*R*power(18)<=power(23)
    assert h<=q<=a-k-a//4
    assert 2*M<=a*a and 1+4*k*B<=B**(4*s)
    assert 2*k+k*k+2+k*(k-1)+(k+2)**2<=20*k**2
    assert (2*h+40*k)*100<=q and q>=1000*k
    # (9)-(12), clearing p and a^1.82 denominators.
    assert 4*L*a*B*B**100//R+2*(k-1)*R*(a*B+a)<=6*a*B**92
    assert M+6*a//B**8<=2*M
    leak=2*power(182)*B**4
    assert (2*a*B**3+leak)*B**120+400*k*M*M<=a*a*B**8
    assert (a*B**3+leak)*B**222<a*a
    assert 2+6*B<B**2
    # (13)-(16). Clear powers of B uniformly.
    assert B**110//(2*B**2)-B**11//2-1-B**103>=B**108//4
    assert B**7<=B**55 and B**7>=12
    assert B**7//(2*B)-2>=1 and B**94>=4
    assert 200*(k+1)<=q and 400*k<=q
    t=power(64)
    P=2*power(88)
    assert t//q>=power(40)//3 and power(40)*t>3*M
    assert P==2*t*q and P<a and 2*t<H
    assert t>=(k-1)*power(63)
    if k>1:
        assert 63*(k-1)*(q-1)>=30*k*q
    else:
        assert t//2-2-q-a*B//t>=power(63)
        assert a*B<=t*B**(722*s)
        assert d>=charge+2*power(88)
        assert a*B+1<=a*a and 49*q>=2000
    assert P+q+charge<=a//(4*B**101)
    assert k*charge+P+3*k*a//B**108<=a//B**7
    assert 3*a//B**7<=k+d
    assert q>(k-1)*k*(k+1)
    assert 6*k*q>=100
    # Adjacent examples of both parities including the odd second row.
    for ap in (a,a+1):
        b=ap+1
        m=2*((ap*B-1)//2)
        for increase in (0,1):
            total=(k+1)*m+2*increase+4*(ap-k-1)
            assert ap<m+increase<=ap*B and 4*B**110<=ap
            assert total<=ap*b-4*ap
            assert 3+2*((total+2*ap-1)//(2*ap))<=b

if __name__=='__main__':
    print('B exponent-of-B min-k max-k samples')
    for B in (4096,4097,8192,10007,32768):
        for s in (1,2):
            ks=sorted({1,2,3,4,11,51,isqrt(B),B//8,B//3,B//2,B-1,B})
            for k in ks:check(B,k,s)
            print(B,2000*s,ks[0],ks[-1],len(ks),flush=True)
