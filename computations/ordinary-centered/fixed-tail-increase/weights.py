from fractions import Fraction as F
from math import factorial as fact, comb, prod
from itertools import combinations as choose, combinations_with_replacement as choose_rep
from collections import Counter
def comp(n,h):
    for cuts in choose(range(1,n),h-1):
        yield tuple(y-x for x,y in zip((0,)+cuts,cuts+(n,)))
def phi(xs):
    return sum(prod(xs[:i]+xs[i+1:]) for i in range(len(xs)))
def mterm(g,r):
    return F((-1)**r*comb(g,r)*fact(g),fact(g+r))
def mus(g,a):
    return sum(mterm(g,r)*prod(F(a+g+i-1,a) for i in range(1,r+1)) for r in range(g+1))
for g in range(1,100):
    m=sum(mterm(g,r) for r in range(g+1))
    y=sum(mterm(g,r) for r in range(4))-F(1,3)
    assert y== F(3*g*g-3*g+24,6*(g+1)*(g+2)*(g+3))
    assert m>F(1,3) and m<=F(1,2)
    if g<=2:assert m==[0,F(1,2),F(5,12)][g]
print('checked m_g for 1..99')
ncomp=0
for a in range(1,17):
    for g in range(1,7):
        sm=0
        freqs=Counter()
        for us in comp(a+g,g+1):
            ncomp+=1
            weight=phi(tuple(a-u for u in us))
            sm+=weight
            assert min(us)>0 and max(us)<=a
            assert a*weight>=a**g*(a-g*g)
            freqs[tuple(sorted(us))]+=1
        assert sm==(g+1)*a**g*comb(a+g-1,g)*mus(g,a)
        assert all(v==fact(g+1)//prod(fact(k) for k in Counter(u).values()) for u,v in freqs.items())
print('ordered deficit compositions',ncomp)
total=outs=adjacent=0
for l in range(2,10):
    for beta in choose_rep(range(1,9),l):
        by_value=Counter(beta)
        coords=[i for i,v in enumerate(beta) if by_value[v]==1]
        N=sum(beta)
        for h in range(2,min(l,6)+1):
            e=sum(prod(t) for t in choose(beta,h-1))
            assert e*fact(h-1)<=N**(h-1)
            total+=1
            bysum=Counter()
            inv={}
            for I in choose(coords,h):
                x=tuple(beta[i] for i in I)
                k=sum(x)
                bysum[k]+=phi(x)
                for J in choose(I,h-1):
                    assert (k,J) not in inv
                    missing=k-sum(beta[i] for i in J)
                    assert missing==beta[next(iter(set(I)-set(J)))]
                    inv[(k,J)]=I
                outs+=1
            assert max(bysum.values(),default=0)<=e
            adjacent+=len(bysum)
print('output profile/order pairs',total,'assignments',outs,'incoming weighted inequalities',adjacent)
