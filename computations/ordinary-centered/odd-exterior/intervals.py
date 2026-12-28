"""Exact integral bounds and checks of the short-string pairing."""
from fractions import Fraction as F
from math import factorial,comb

def main_interval():
    # Integrate .9 u^2 (1-u^2/48)^8 (1-5u^2/96)^4 on [0,5/2].
    x=F(5,2)
    return F(9,10)*sum(comb(8,i)*comb(4,j)*F(-1,48)**i*F(-5,96)**j
                *x**(2*i+2*j+3)/(2*i+2*j+3)
                for i in range(9) for j in range(5))

def tail(c,u):
    a=c/6
    return (u/(2*a)+1/(4*a*a*u))/sum((a*u*u)**j/factorial(j) for j in range(18))

def arithmetic():
    g=main_interval()
    assert g>1
    print("central lower bound exceeds",int(1000*g)/1000)
    assert F(31,20)**2<F(5,2)
    assert F(141,25)**2<32
    for c,u in [(F(9,10),F(141,25)),(F(49,100),F(10))]:
        g=tail(c,u)
        assert g<F(1,4)
        print("intermediate bound below",(int(1000*g)+1)/1000)
    a=[1]+[0]*144
    for n in (2,3,4):
        for i in range(n,len(a)):a[i]+=a[i-n]
        if n==3:
            for i in range(2,len(a)):
                assert a[i]-(a[i-6] if i>=6 else 0)==1
                assert abs(a[i]-F(i,6))<=1
        if n==4:
            for i in range(12,len(a)):
                assert 2*(a[i]-a[i-12])==i-3*(i%2)
    print("two period identities checked")

def mult(n,P):
    a=[1]+[0]*(n*P//2)
    for i in range(1,n+1):
        for j in range(i,len(a)):a[j]+=a[j-i]
        for j in range(len(a)-1,P+i-1,-1):a[j]-=a[j-P-i]
    return {n*P-2*i+1:v-(a[i-1] if i else 0) for i,v in enumerate(a)}

def check(n):
    r={2:2,3:6,4:12}[n]
    tests=0
    for h in (130,131,132,137,138,139,143,144,149,155,169,257,312):
        for P in (*range(2*h,2*h+24),3*h,6*h-1):
            comp=mult(n,P)
            used=set()
            for E,t in comp.items():
                if E>=h or not t:continue
                H=h+(E-h)%r
                dest=2*H-E
                assert dest not in used and dest>h
                assert comp[dest]>=t
                used.add(dest)
                tests+=1
    print("index",n,"matched short lengths",tests)

if __name__=='__main__':
    arithmetic()
    for n in (2,3,4):check(n)
