"""Finite margins for the proof. No claim to compute enormous plethysms."""
from fractions import Fraction as F


def audit(a,n,L):
    assert a>=10**12 and 10000<=n<=a//10**7 and 2<=L<=a//10
    c=a//4000
    qmin=((a+3)//4)*2
    qmax=(3*a//8)*2
    assert 10*((qmax-qmin)//2+1)>=a
    assert 2*a<=a+1+qmin+n*(c+1)
    assert 2*(a+1+qmax+n*a)-a<=a*c
    assert qmax<=a-1-n
    assert qmax+n+2<a
    assert qmin+n+2-2*c-1>2*n+1
    assert (n-1)*(c+1)>=2*a
    assert n+L<=a//4 and 2*(n+L)<=a-c
    assert (a+1)*(a+2)<=4*(a//2+1)*(a//2+2)
    assert 2*(a-a//2)>=a-c
    assert 32*(a-c)*(a+n+L)<=40*a*a
    return F(a,20)*F(n,7*a)**(2*L)


def main():
    count=0
    for a in [10**12+j for j in range(4000)]+[10**k for k in range(12,120)]:
        for n in (10000,a//10**7):
            for L in (2,3,5):
                audit(a,n,L)
                count+=1
    print("integer parameter audits",count)
    for k in (8,10,12,16,24):
        x=10**k
        a,n=x**5,x**4
        gap=audit(a,n,2)
        assert gap==F(x,20*7**4) and gap>1
        # log(a) < 3*(5*k), so the earlier area bound applies
        # once the displayed test is met.
        old=(n+2)*10**14*(15*k)**2<=a
        print("a=10^%d n=10^%d L=2 guaranteed X/Y > %d old area certified %s" %
              (5*k,4*k,gap.numerator//gap.denominator,old))
    for k in (64,128,256,512,1024):
        a,n=10**k,10**(k-7)
        # Compute floor(log(a)/(4 log(7a/n))) without floating point.
        L=0
        while (7*10**7)**(4*(L+1))<=a:
            L+=1
        ratio=audit(a,n,L)
        assert (20*ratio)**2>=a
        print("a=10^%d L=%d square-root lower bound verified"%(k,L))


if __name__=="__main__":
    main()
