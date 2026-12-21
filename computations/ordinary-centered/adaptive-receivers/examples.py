"""Check finite sufficient tests, witness parameters and separation from the previous bound."""
from math import comb
from fractions import Fraction as Q
from schedule import c,maximum,rt
assert __debug__


def check(L,a,b,D,S,J):
    g=b-a
    z=a-g
    t=g+2*c(L)
    m=a-L
    d=b-t
    I=a-t-c(L)+1-L
    h=d//D
    assert 1<=g<a and a>=max(16*L**3*(4*L+1),D+g+2*L)
    assert 1<=t<a and 1<=I<=m and 1<=h<=m
    # Concavity in j makes the endpoints sufficient for jt > (L+j)^2.
    assert g<=a-L and min(t-(L+1)**2,g*t-(L+g)**2)>0
    k=I
    A=k*I-comb(k,2)-L
    B=h*(d+1)-D*comb(h+1,2)-L*L
    assert S<min(A,B)
    first=a*b-(m-1)*t-S
    second=t+S
    assert first>=second>=t and first+second+(m-2)*t==a*b
    degree,rem=divmod(S,2*J)
    bracket=degree-2
    assert rem==0 and t%2==bracket%2==0 and bracket>0
    assert 2*J*bracket+4*J==S
    assert 4*J<=m and t+bracket+4*J<=b and 2*(J+1)<=a
    padding=a*(b-4*J)-m*t-4*J*bracket
    assert padding>=0 and first==t+2*J*bracket+padding+4*J*(a-1)
    return (first,second,t,m-2,k,h,A,B,bracket,J+1)


def family(L):
    D=8*L*5**L
    a=4*L*D
    z=2*D
    b=2*a-z
    S=a*L//2
    J=a//8
    assert Q(b,a)==2-Q(1,2*L)
    assert z>=D+2*L and D>4*L**2+2 and a>=4*D
    assert S<min(Q(z*z,8)-L,Q(a*a,4*D)-L**2)
    result=check(L,a,b,D,S,J)
    assert result[-2]==2*L-2 and result[-1]==a//8+1
    if L>=8:
        initial=c(L)+L*(3*c(L)+4*L+2)
        lower=(L+1)**(L-2)*initial
        assert lower>a and L+2>5*Q(L+1,L)**2
        if L<=40:
            assert rt(L)-c(L)>=lower
    return (L,a,b,S,*result)


def finite_case():
    a,b,L=100000,187500,4
    D=maximum(L)
    assert D==1692
    result=check(L,a,b,D,2000000,20000)
    first,second,t,count,k,h,A,B,bracket,copies=result
    assert (first,second,t,count)==(9994437700,2087540,87540,99994)
    assert (k,h,A,B,bracket,copies)==(12437,59,77345699,2902843,48,20001)
    # RT, same L. Any admissible cut has d <= a, with D = 9280.
    # Ignoring the subtraction L^2 only enlarges the threshold.
    assert rt(L)==9280
    upper=max(i*(a+1)-rt(L)*comb(i+1,2) for i in range(1,a//rt(L)+1))
    assert upper==489610 and second-(a-1)>upper
    assert rt(L+1)-c(L+1)>a
    # Include cuts with g+L > a in the argument for d <= a at L=4.
    g=b-a
    assert L+g<=a and L*g>3*a
    valid=denied=0
    for t0 in range(1,a):
        if g*min(t,t0)<=(L+g)**2:
            denied+=1
            continue
        valid+=1
        assert b-t0<=a and second-t0>upper
    print("finite example",*result)
    print("RT cuts already failing at l = g + L",denied)
    print("remaining RT cuts failing the prefix",valid,"relaxed maximum",upper)


if __name__=="__main__":
    finite_case()
    for L in range(2,1001):
        data=family(L)
        if L in [2,4,8,10]:
            print("family L a b S first second t count k h A B bracket copies")
            print(*data)
    print("family instances",999)
