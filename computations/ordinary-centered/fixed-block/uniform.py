"""Integer checks for the explicit cutoffs and losses in Section 8."""
from math import comb,factorial
from fractions import Fraction
from collections import Counter

def icbrt(n):
    x=1<<((n.bit_length()+2)//3)
    while x**3>n:x=(2*x+n//(x*x))//3
    assert x**3<=n<(x+1)**3
    return x

def constants(k,st):
    g=Fraction(1,10**4*k*k)
    delta=g/(8*k)
    L=(10**7*k**4)**k
    M=comb(L+k-1,k-1)
    A=delta*(L+1)
    r=(2*L)**k
    eps=Fraction(2*k,L+1)
    assert eps==g/(4*A) and eps<=g/4
    assert L*delta**k==(125*k)**k>=4**(k+1)*factorial(k-1)
    assert A>=16 and A*delta**(k-1)>=2**(2*k+2)*factorial(k-1)
    assert comb((A.numerator-1)//(2*A.denominator)+k,k)>=M
    assert max(k,factorial(k+1),1/g,L,M)<=r
    assert eps+g/2+(k+1)*g<Fraction(3,10000*k)
    assert A*eps+delta*(k-1)*(1+eps)<=g/2
    assert r>=1000
    # At a=r^100 the loss bound is at most r^10 bits.
    assert 20*(M+k+1)**2*(2+100*r.bit_length())<=r**10
    assert 2*r**10<=r**33 and 2*r**2<r**33
    st['uniform cutoff ranks']+=1
    return L,r,g,M

def endpoint(k,L,r,g,M,st):
    a0=r**100
    if k==3:
        n=0
        h=1
        while h<=a0:h*=10;n+=1
        assert 10**(n-1)<=a0<10**n
        print('rank 3, L and number of digits of a_0',L,n)
    for a in (a0,a0+1,8*a0+3):
        q=icbrt(a)
        H=a//g.denominator
        E=2*((H+2)//2)
        assert H>=max(L+4*q+1,g*a/2)
        assert k*E>H and E<=g*a+2
        assert 4*q*M<a and q>(k-1)*(factorial(k+1)-1)
        assert 40*(M+k+1)**2*(4*a).bit_length()<=q
        assert 2*(k+1)*a+Fraction(a*a,100*k)<a*a
        # Since a <= 9 r^100, a^0.53 < 4 r^53.
        err=4*r**53+3+q*(L+4*q+1)+2*(k+1)
        assert err*10000*k<6*a
        for u in (0,1,9*a//(1000*k),a//(100*k)):
            F=2*((u+1)//2)
            assert E+F>=u and k*E+min(F-u,0)>H
            assert (a-a//(100*k)+g*a+err+(k+1)*E+F-u)*1000*k<=(1000*k-9)*a
            st['row gap checks']+=1
        st['integer boundary checks']+=1

if __name__=='__main__':
    st=Counter()
    for k in range(3,51):
        L,r,g,M=constants(k,st)
        if k<=8:endpoint(k,L,r,g,M,st)
    for x,v in sorted(st.items()):print(x,v)
