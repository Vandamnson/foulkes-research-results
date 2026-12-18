"""Exact finite products and strip capacities, with a count-transition diagnostic."""
from itertools import product
from fractions import Fraction as Q
from math import prod,exp,log,log1p,fsum
assert __debug__


def telescope():
    tests=0
    for a in range(3,11):
        for x in (Q(3,4),Q(8,9)):
            for Y in ((Q(1,3),),(Q(1,2),Q(1,4))):
                def modes(n):
                    for w in product(range(n+1),repeat=len(Y)):
                        if sum(w)>n: continue
                        word=prod(y**i for y,i in zip(Y,w))
                        for t in range(n-sum(w)+1):
                            if t+sum(w)>0:
                                yield t,sum(w),x**t*word
                vals=list(modes(a))
                ratio=prod(1-v for _,_,v in vals)/prod(
                    1-v/x for i,j,v in vals if (i,j)!=(1,0))
                extra=prod(1-v for i,j,v in vals if i+j==a)
                colored=prod(1-v/x for i,j,v in vals if i==0)
                assert ratio==extra/colored
                tests+=1
    print('Exact singleton product cancellations',tests)


def strips():
    tests=0
    for cap in product(range(4),repeat=3):
        if not sum(cap): continue
        for costs in ((1,2,5),(2,2,5),(4,4,4)):
            # A final unrestricted slot at the last price covers
            # all remaining lower rows in the upper estimate.
            for n in range(sum(cap)+1):
                lost=0
                rem=n
                for c,v in zip(cap,costs):
                    lost+=min(rem,c)*v
                    rem=max(0,rem-c)
                for choices in product(*(range(c+1) for c in cap)):
                    j=max(n,sum(choices))
                    charge=sum(i*v for i,v in zip(choices,costs))+(j-sum(choices))*costs[-1]
                    assert charge>=lost+(j-n)*costs[0]
                    tests+=1
    print('Greedy strip inequalities',tests)


def rectangles():
    tests=0
    x=Q(2,3)
    for a in range(1,14):
        v=[Q(1)]+[Q(0)]*24
        for i in range(1,a+1):
            for j in range(1,len(v)):
                v[j]+=v[j-1]*x**i
        norm=prod(1-x**i for i in range(1,a+1))
        for h in range(len(v)):
            assert sum(v[:h+1])*norm==prod(1-x**(h+i) for i in range(1,a+1))
            tests+=1
    print('Exact rectangular distribution identities',tests)


def transition():
    # One fixed secondary radius. The exact truncated pure product
    # ratio is evaluated by the layer and the extra secondary modes.
    y=0.4
    cp=exp(-fsum(log1p(-y**i) for i in range(1,100)))
    c0=1/(1-y)
    assert cp>c0
    print('Limiting constants C+ %.8f C0 %.8f'%(cp,c0))
    for R in (16,64,256,1024,4096,16384):
        x=exp(-1/R)
        a=round(R*log(R))
        layer=lambda n: fsum(log1p(-x**(n-i)*y**i) for i in range(min(n,99)+1))
        t=exp(layer(a)-fsum(log1p(-y**i/x) for i in range(1,min(99,a)+1)))
        c=-layer(a+1)/x**(a+1)
        # Compare n=a with the predicted centered count after a
        # deterministic shift using its limiting secondary mean.
        h=a-round(R*log(cp))
        cdf=exp(fsum(log1p(-x**(h+i)) for i in range(1,a+1)))
        model=exp(-cp*R*x**a)
        print('R %5d ratio %.8f layer %.8f shifted CDF %.8f model %.8f'%(R,t,c,cdf,model))
    assert abs(t-cp)<0.0005 and abs(c-c0)<0.0005 and abs(cdf-model)<0.0005


if __name__=='__main__':
    telescope()
    strips()
    rectangles()
    transition()

