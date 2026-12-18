"""Exact degree sums, rectangle arithmetic and quantitative interval gaps."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
from math import exp,expm1,fsum,log,log1p,pi
assert __debug__


def li2(x):
    if x>.5:
        return pi*pi/6-log(x)*log1p(-x)-li2(1-x)
    return fsum(x**j/(j*j) for j in range(1,65))


def optimum(l,r,w,Y):
    left,right=0.,1.
    for _ in range(65):
        x=(left+right)/2
        if w:
            c=fsum(log1p(-x*y*exp(-l*w))-log1p(-x*y) for y in Y)/w
        else:
            c=l*fsum(x*y/(1-x*y) for y in Y)
        if c<r:left=x
        else:right=x
    assert abs(c-r)<1.e-9
    if w:
        F=fsum(li2(x*y)-li2(x*y*exp(-w*l)) for y in Y)/w
    else:
        F=-l*fsum(log1p(-x*y) for y in Y)
    return x,F-r*log(x)


def degree():
    checks=0
    for a in (5,10,24,50):
        for x in combinations_with_replacement([Q(1),Q(9,10),Q(1,2),Q(1,20)],4):
            u=sum(1 for v in x if v*v>=a*(1-v)**2)
            for j in (1,2,3):
                h=[Q(1)]*(a+5)
                for v in x:
                    r=v**j
                    for i in range(1,len(h)):
                        h[i]+=r*h[i-1]
                for f in range(a+1,a+5):
                    assert h[f-1]<=h[f]<=h[f-1]*(1+Q(len(x),f))
                    assert h[f]<=h[f-1]*(1+Q(3*(1+u),f))
                    checks+=1
    print('Degree ratio tests',checks)


def clip():
    checks=0
    for a in (37,200):
        unit=2*a*a
        for d in range(2,7):
            K=d*d
            for cuts in product((0,1,2),repeat=d):
                gap=[v*K*unit+i*(a+1) for i,v in enumerate(cuts)]
                gap[0]+=(-sum((i+1)*g for i,g in enumerate(gap)))%a
                new=[v if v<K*unit else K*unit+v%unit for v in gap]
                removed=[(v-w)//unit for v,w in zip(gap,new)]
                size=sum((i+1)*g for i,g in enumerate(new))
                assert size%a==0
                for i in range(d):
                    assert sum(gap[i:])==sum(new[i:])+unit*sum(removed[i:])
                    assert not sum(removed[i:]) or sum(new[i:])>=K*unit
                if any(removed):
                    assert 2*K*a<=size//a<=2*(K+1)*d*d*a
                checks+=1
    print('Exact clipped gap tests',checks)


def integral():
    count=0
    factors=[]
    for w in [0.,.1,.9,2.4]:
        for n in (1,2,8,20):
            weights=(1.,)+tuple(.55/(1+i) for i in range(n))
            for r in (1.001,1.125,2.,5.):
                x,V=optimum(1,r,w,weights)
                y,W=optimum(r,1,w,weights)
                K=expm1(-w*r)/expm1(-w) if w else r
                assert x+1.e-12>=K*y
                # Integrate only the second power at the first extra entry.
                low=log(2)*(.5*weights[1]/(1+r*fsum(weights)))**2
                low*=(K*K-K)*exp(-2*w)
                assert V-W>=low>0
                factors.append((V-W)/low)
                count+=1
    print('Quantitative interval tests',count,'minimum factor over lower estimate %.5f'%min(factors))


if __name__=='__main__':
    degree()
    clip()
    integral()

