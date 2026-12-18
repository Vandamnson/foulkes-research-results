"""Check the strict interval inequality and its square derivative."""
from fractions import Fraction as Q
from math import prod,log,log1p,exp,expm1,fsum
from itertools import product
assert __debug__


def exact():
    tests=0
    for k in (1,2,3,4):
        for betas in product((Q(1,3),Q(4,5),Q(9,10)),repeat=k):
            B=prod(betas)
            for part in (Q(1,4),Q(1,2),Q(7,8)):
                A=B+(1-B)*part
                K=(1-B)/(1-A)
                C=(A-B)/((1-A)*(1-B))
                vals=[]
                for beta in betas:
                    x=(1-beta)/(1-A*beta)
                    alpha=(1-x/K)/(1-B*x/K)
                    assert 1-alpha==(1-beta)/(1+C*(1-beta))
                    vals.append(alpha)
                assert (prod(vals)==A if k==1 else prod(vals)<A)
                tests+=1
    print('Exact optimizer inequalities',tests)


def optimum(l,n,w,ys):
    def count(z):
        if not w: return l*fsum(z*y/(1-z*y) for y in ys)
        return fsum(log1p(-z*y*exp(-w*l))-log1p(-z*y) for y in ys)/w
    lo,hi=0.,1.
    for _ in range(65):
        z=(lo+hi)/2
        if count(z)<n: lo=z
        else: hi=z
    assert abs(count(z)-n)<1.e-11
    if not w:
        area=-l*fsum(log1p(-z*y) for y in ys)
    else:
        # Integrate the power series for -log(1-x). Tail is bounded
        # by len(ys)*l*z**(j+1)/((j+1)*(1-z)).
        terms=[]
        for j in range(1,50000):
            terms.append(-expm1(-w*l*j)*fsum((z*y)**j for y in ys)/(w*j*j))
            if len(ys)*l*z**(j+1)/((j+1)*(1-z))<1.e-14: break
        else: raise ValueError('tail too large')
        area=fsum(terms)
    return z,area-n*log(z)


def numerics():
    logs=[]
    gaps=[]
    cases=0
    for w in (0.,0.13,0.5,1.2):
        for ys in ((1.,),(1.,0.02),(1.,0.4),(1.,0.9,0.5),
                   tuple(0.7**i for i in range(20))):
            z,_=optimum(1,1,w,ys)
            g=log(z)-fsum(log1p(-z*y*exp(-w)) for y in ys)
            if len(ys)>1:
                assert g<-1.e-9
                logs.append(g)
            else: assert abs(g)<1.e-12
            for r in (1.01,1.3,2.,3.):
                x,T=optimum(1,r,w,ys)
                y,S=optimum(r,1,w,ys)
                K=expm1(-w*r)/expm1(-w) if w else r
                if len(ys)>1:
                    assert T-S>1.e-9 and x>K*y
                    gaps.append(T-S)
                else: assert abs(T-S)<1.e-11 and abs(x-K*y)<1.e-12
                cases+=1
    print('Integral comparisons',cases,'strict',len(gaps),'minimum strict gap %.9f'%min(gaps))
    print('Square derivatives',20,'strict',len(logs),'largest strictly negative %.9f'%max(logs))


if __name__=='__main__':
    exact()
    numerics()

