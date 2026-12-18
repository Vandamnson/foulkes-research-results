"""Rational density constants and exact finite differences at tied and edge weights."""
from fractions import Fraction as Q
from math import comb,factorial
from holes import character,raw,colored
assert __debug__


def spline(d,x,j):
    # d uniforms on [0,1], j-th derivative of their density.
    power=d-j-1
    return sum((-1)**i*comb(d,i)*max(x-i,Q(0))**power
               for i in range(d+1))/factorial(power)


def lead(d,u):
    if not u:
        return -spline(d,Q(d,2),2)/2
    return spline(d,(d-u)/2,1)/u


def density():
    trials=0
    for d in range(4,31):
        for j in range(4*(d-1)+1):
            u=Q(j,4)
            val=lead(d,u)
            assert val>0
            if u<=1:
                assert val>=Q(1,4)**(d-2)
            else:
                assert val>=Q(1,8*d)**(d-2)/u
            v=abs(u-1)
            assert val*u==spline(d-1,(d-1-v)/2,0)-spline(d-1,(d-2-u)/2,0)
            trials+=1
    print('Density bounds and recursion',trials)


def average():
    trials=0
    for d in range(4,13):
        for a in (6,17,32):
            sizes=[a+(i%3)-1 for i in range(d)]
            poly=[1]
            for j in sizes:
                nxt=[]
                s=0
                for k in range(len(poly)+j):
                    if k<len(poly):
                        s+=poly[k]
                    if k>j:
                        s-=poly[k-j-1]
                    nxt.append(s)
                poly=nxt
            poly=[0]+poly+[0]
            M=sum(sizes)
            for k in range(M%2,M+1,2):
                i=(M-k)//2+1
                mult=poly[i]-poly[i-1]
                second=sum(poly[j+1]-2*poly[j]+poly[j-1] for j in range(i,i+k+1))
                assert second==-2*mult and mult>=0
                trials+=1
    print('Second differences at all legal binary weights',trials)


def ratios():
    # c=1, one extra row of length p+1, no old deficits.
    print('p q    a    D   center/leading    middle/leading')
    for p,q in ((1,2),(2,1),(2,2)):
        d=2*p+q
        gain=Q(1,factorial(p)*factorial(p)*factorial(q))-Q(1,factorial(p+q)*factorial(p))
        for a in (20,40,80,160):
            S=character(a,a+q-1,(p,),())
            T=character(a+q,a-1,(p,),(1,)*q)
            vals=[]
            for k in (p%2,2*a+p%2):
                pred=(k+1)*a**(d-3)*gain*lead(d,Q(k,a))
                assert pred>0 and T[k]>S[k]
                vals.append(float((T[k]-S[k])/pred))
            print('%d %d %4d  %3d     %.7f         %.7f'%(p,q,a,d,*vals))
            raw.cache_clear()
            colored.cache_clear()


if __name__=='__main__':
    density()
    average()
    ratios()

