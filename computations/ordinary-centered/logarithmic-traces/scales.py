"""Grouped rational checks of the two orientations and examples of growing depth."""
from fractions import Fraction as Q
from itertools import accumulate


def stats(groups):
    r=sum(p for p,x in groups)
    m=sum(p*x for p,x in groups)
    xi=Q(m,r)
    L=sum(p*(x-xi)**2 for p,x in groups)
    R=sum(p*q*(x-y) for i,(p,x) in enumerate(groups) for q,y in groups[i+1:])
    assert R==sum(p*(r-p-2*s)*x for s,(p,x) in zip(
        accumulate((k for k,u in groups),initial=0),groups))
    x=(L+R)/(r*r-1)
    F=max(1,max(abs(y-xi)/r for p,y in groups if p))
    return xi,x,F,x/F**2


def test():
    total=cuts=examples=0
    for t in range(2,27):
        for b in [2**k+1 for k in [10,14,18,30,60,250,1000]]:
            for q in (1,2,b//6,b//3):
                a=b-q
                r=b-t
                l=a-t
                h=r//2
                m=h*a
                u,v=divmod(a*b-m,t)
                leaders=[u+1]*v+[u]*(t-v)
                assert sum(leaders)+m==a*b and min(leaders)>=a
                tail=[(h,a),(r-h,0)]
                xi,x,F,w=stats(tail)
                yi,y,G,p=stats([(h,a),(l-h,0)])
                assert (r*r-1)*x-(l*l-1)*y==q*m*(1+Q(m,l*r))
                assert G<=3*F and y<=x*Q(r*r-1,l*l-1)
                assert w>=Q(b,10) and w<=2*b
                assert sum((z-xi)/b for z in leaders)==a-xi
                assert sum((z-yi)/a for z in leaders)==b-yi
                total+=1
                if q==1:
                    examples+=1
                    for i in range(t):
                        groups=[(1,x) for x in leaders[i:]]+tail
                        z,x0,F0,w0=stats(groups)
                        assert w0<=30*t*t
                        assert x0*((b-i)**2-1)>=x*(r*r-1)
                        cuts+=1
    print('Grouped padding and allocation means:',total,'examples, including',examples,'adjacent')
    print('All earlier cuts checked:',cuts,'at ranks up to 2^1000 + 1')


if __name__=='__main__':
    assert __debug__
    test()

