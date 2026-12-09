"""Verify the general third-part-four character symbolically and by direct weights."""
from collections import Counter
from math import prod
from check_fourth_part_adjacent import weights
from check_third_part_three import gaussian, multiplicity, shifted_sum


def partitions(n, maximum):
    if not n:
        yield ()
    for k in range(1,min(maximum,n)+1):
        for tail in partitions(n-k,k):
            yield (k,)+tail


def symbolic():
    import sympy as s
    q,x,y=s.symbols('q x y')
    def raw(x,y,j):
        result=0
        for mu in partitions(j,j):
            k=len(mu)
            value=prod(1-x*y/q**i for i in range(k,4))
            value*=prod(1-y/q**i for i in range(k))
            for degree,number in Counter(mu).items():
                value*=prod((1-x*q**(i-degree))/(1-q**i) for i in range(1,number+1))
            result+=value
        return result
    diff=lambda j:raw(x,y,j)-raw(y,x,j)
    exact=diff(4)-(1+1/q)*diff(3)+diff(2)/q
    h=(1-x)*(1-x/q)*(1-y)*(1-y/q)
    b=h*(1-x/q**2)/(1-y/q)
    c=h*(1-y/q**2)/(1-x/q)
    num=q**4*(1+q-q**2)-(x+y)*(1-q+q**3-q**5+q**6)+x*y*(q**2+q-1)
    ell=x/q**5*num/((1-q)*(1-q**2))
    model=(x-y)/(x*(1-q))*(ell*h-x*y/q**3*b-x**2/q**3*c)
    assert s.cancel(s.together(exact-model))==0


def excess(a,b,t):
    d=b-a
    def c(x):
        return max(0,1+x//2)
    def f(x):
        if x<0: return 0
        if x<4: return (1,0,1,1)[x]
        return (x-3)//2 if x%2 else x//2
    return c(a+d-4-t)-c(a-4-t)-f(d+1-t)+f(1-d-t)


def character(a,b):
    n,d,M=a-2,b-a,a+b-4
    H,B,C=[gaussian(M,k) for k in (n,n-1,n+1)]
    result=[0]*(a*b-3)
    for i in range(d):
        for j in range(M):
            shifted_sum(result,H,a-1+i+j)
        shifted_sum(result,B,a+b-3+i,-1)
        shifted_sum(result,C,2*a-3+i,-1)
    for t in range(b-3):
        mult=excess(a,b,t)
        for k in range(M-t,M+t+1):
            shifted_sum(result,H,k,mult)
    assert result==result[::-1]
    return result


def verify(a,b):
    coef=character(a,b)
    last=(a*b-4)//2
    src,dst=weights(a,b,last+1),weights(b,a,last+1)
    for r in range(4,last+1):
        shape=(a*b-r-4,r,4)
        actual=multiplicity(dst,shape)-multiplicity(src,shape)
        assert coef[r]-coef[r-1]==actual>=0,(a,b,shape,actual)
    return last-3


if __name__=='__main__':
    symbolic()
    cases=[(a,a+d) for a in range(6,15) for d in range(2,12)]
    cases.extend([(6,45),(13,39),(20,22),(20,23)])
    count=sum(verify(a,b) for a,b in cases)
    print(f"Rational identity verified; {count} exact ternary gaps in {len(cases)} pairs.")
