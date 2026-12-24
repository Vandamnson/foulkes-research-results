"""The fixed-point expansion by coefficients and by Poisson moments."""
from functools import cache
from itertools import product
from collections import Counter
from fractions import Fraction
from math import comb,factorial
from groups import chi, classes, convolve, parts
from comparison import weyl
assert __debug__


@cache
def direct(P,t):
    # Choose monomials at P separate levels. A monomial repeated m times
    # among those levels has binomial(P+m-1,m) assignments.
    counts={(0,(0,0,0)):1}
    for w in product(range(t+1),repeat=3):
        if not 0<sum(w)<=t:
            continue
        new=Counter()
        for (k,u),v in counts.items():
            for m in range((t-sum(u))//sum(w)+1):
                new[k+m,tuple(x+m*y for x,y in zip(u,w))]+=comb(P+m-1,m)*v
        counts=new
    return counts


@cache
def long(P,q,t):
    # Coefficients of exp(E) by the z derivative.
    if not t:
        return {():Fraction(1)} if q==0 else {}
    out=Counter()
    for j in range(2,min(q,t)+1):
        for i in range(1,t//j+1):
            new=convolve({tuple(j*k for k in p):Fraction(P,q*w) for p,w in classes(i)},
                         long(P,q-j,t-i*j))
            out.update(new)
    return out


@cache
def coefficient(shape,P,q):
    # Polynomial in the number of fixed points.
    t=sum(shape)
    out=Counter()
    for d in range(t+1):
        for b,x in long(P,q,t-d).items():
            for p,w in classes(d):
                out[len(p)]+=x*chi(shape,p+b)/w
    return out


@cache
def stirling(n,k):
    if not n:
        return int(not k)
    if not k:
        return 0
    return stirling(n-1,k-1)+k*stirling(n-1,k)


def poisson(shape,P,k):
    result=moment=0
    for q in range(k+1):
        poly=coefficient(shape,P,q)
        u=k-q
        # Exact coefficient after multiplying by exp(-Pz).
        for l in range(u+1):
            value=sum(x*l**d for d,x in poly.items())
            result+=Fraction(P**l*(-P)**(u-l),factorial(l)*factorial(u-l))*value
        # Independently expand powers of l in falling factorials.
        moment+=P**u*sum(stirling(d,u)*x for d,x in poly.items())
    assert result==moment
    return result


def main():
    seen=Counter()
    control=None
    for t in range(1,10):
        for shape in parts(t):
            if len(shape)>3:
                continue
            for P in (1,2,4):
                for k in range(t+1):
                    calc=poisson(shape,P,k)
                    val=sum(sign*direct(P,t).get((k,b),0)
                            for b,sign in weyl(shape+(0,)*(3-len(shape))))
                    assert val==calc>=0
                    seen["coefficients"]+=1
                    seen["positive"]+=bool(val)
                    poly=coefficient(shape,P,k)
                    for l in range(t+2):
                        part=sum(x*l**d for d,x in poly.items())
                        if part<0:
                            seen["negative individual fixed point terms"]+=1
                            if not control:
                                control=(shape,P,k,l,str(part))
    for key,count in sorted(seen.items()):
        print(key,count)
    print("negative example shape, levels, longer-cycle count degree, fixed points, value",control)
    assert control


if __name__=="__main__":
    main()
