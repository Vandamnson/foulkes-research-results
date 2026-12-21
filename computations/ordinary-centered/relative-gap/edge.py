"""Finite interval in Proposition 4. Use raw cycles from mixed_check.py."""
from math import comb
from mixed_check import approx, coefficients
assert __debug__


def run(a,b,h,tau):
    A=min(a,3*h,3*(b-a))
    assert 1024<=A and a<b<=2*a and h<=a-2
    e=sum(tau)
    assert 1<=100*e<=A
    R=h+2-e
    L=a-h-2
    start=1+comb(R,2)+sum(comb(r,2) for r in tau)
    last=L+(A+7)//8
    assert 8*(last-L-1)<A<=8*(last-L)
    assert 2*(start+last)+h+e<=a*b
    s,t=(coefficients(n,f,h,tau,start+last) for n,f in [(a,b),(b,a)])
    vals=approx(a,h,tau,last)
    assert not any(s[tau[0]+1:start]) and not any(t[tau[0]+1:start])
    assert all(t[start+i]-s[start+i]==gap for i,gap in enumerate(vals))
    assert all((x>0)==(i>L) and x>=0 for i,x in enumerate(vals))
    assert vals[L+1]==1
    print("Finite check a b h tau",a,b,h,tau)
    print("Zero below m",start,"first strict",start+L+1,"last m",start+last)
    print("Last S T difference",s[-1],t[-1],vals[-1])


if __name__=="__main__":
    for h,tau in [(342,(1,1)),(512,(2,1)),(1022,(2,2))]:
        run(1024,1536,h,tau)
    run(1800,2160,360,(2,1))
    a=2**40
    u=a//(8192*40)
    assert 8192*u*40<=a<8192*(u+1)*40
    assert u*u>a
    print("Arithmetic only for the second interval at a",a,"through J",u*u)
