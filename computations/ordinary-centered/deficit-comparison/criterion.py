"""Integer test from Deficits.md. All quantities refer to whole binary spaces."""
from math import comb, factorial
from fractions import Fraction


def binom(n,k):
    return comb(n,k) if n>=k>=0 else 0


def bound(a,d,q,M):
    # Dimension upper bound after removing the common tableau count.
    L=a+d-q
    value=Fraction()
    for j in range(min(M,a)+1):
        profiles=binom(M-1,j-1) if M else int(j==0)
        value+=Fraction(binom(L+1,a-j)*profiles*(L+M+1)**j, factorial(j))
    return value


def test(a,d,q,M,e=None,z=None,details=False,propagate=False):
    assert a>=3 and d>=1 and q%2==1 and 1<=q<=a and 0<=M<=q*(a-3)
    if propagate:
        assert q>=7 and d>=2
    d0=max(q-1,d) if propagate else d
    if M<q-d0-1:
        return True
    P=M+d*q
    u=P-q-d+1
    R=a+d-P
    V=a-q+1
    if P>a or P<min(M,a-3)+d+2:
        return False
    if e is None:
        e=2*(d*q//8)-1
    s=u-e
    F=R-2*s-2
    if z is None:
        z=a*d*q//(100*P)
    if e<5 or not e%2 or s<1 or not (0<=z<=min(F,V) and z//3+1>=P):
        return False
    p=(e+1)//2
    A=(p-1)*(R-2)-2*s
    B=p*(R-2)-2*s+2
    W=s*(F-z)
    shift=V-z-4*((V-z-W//P)//4)
    if not 0<=shift<=V-z or A<0:
        return False
    assert B-A==R
    Z=(2*M-q+d0+1)*a-M*M+(3*a if propagate else 0)
    close=max(s*F-P*shift,P*(shift+z)-W)
    if close>A+B or W+P*shift<max(R,Z):
        return False
    high=bound(a,d0,q,M)
    low=Fraction(comb(s+z,s)*comb(z//3+1,P),(s*z+1)*(P*z+1))
    if details:
        print('q d M',q,d,M,'a',a,'e s z',e,s,z,'max diff',close,'limit',A+B,
              'sum',W+P*shift,'required',max(R,Z),'dimension advantage in bits at least',
              (low/high).numerator.bit_length()-(low/high).denominator.bit_length()-1)
    return low>=high


def uniform(q,d,M):
    # X=a/P >= (6000 K)^(4K) at the returned integer, K=P/(d*q).
    P=M+d*q
    return P*( (6000*P+q*d-1)//(q*d) )**((4*P+q*d-1)//(q*d))


def run():
    count=0
    for q in (3,5,11,33,65,79):
        for d in (1,2,7,32):
            if q*d<65: continue
            for M in (max(0,q-d-1),q,q+1,2*q):
                a=uniform(q,d,M)
                assert test(a,d,q,M),(a,d,q,M)
                count+=1
    print('sampled uniform sufficient thresholds',count)
    count=0
    for q in [7,15,31,65,79,129]:
        for h in [2,3,9,12,31]:
            if q*h<65:continue
            for M in [0,1,q,2*q]:
                a=uniform(q,h,M)
                assert test(a,h,q,M,propagate=True)
                count+=1
    print('sampled propagation thresholds',count)
    cases=[(65,1,65),(65,2,65),(101,1,202),(101,3,101),(3,25,0),(129,5,128)]
    for q,d,M in cases:
        P=M+d*q
        for i in range(50):
            a=P*2**i
            if test(a,d,q,M):
                assert test(a,d,q,M,details=True)
                break
        else:
            raise AssertionError('no passing point in search range')


    for q,M in [(65,65),(65,0),(101,101),(201,402)]:
        for j in range(60):
            a=(M+2*q)*2**j
            if test(a,1,q,M) and test(a,2,q,M,propagate=True):
                print('all gaps at a=%d q=%d M=%d' % (a,q,M))
                break
        else:
            raise AssertionError('no all-gap point')


if __name__=='__main__':
    run()
