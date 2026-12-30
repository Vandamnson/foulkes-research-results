"""Exact tests of leading coefficients in the positive-site translation kernel."""
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"singleton-angles"))
from angles import rank

assert __debug__


def vectors(weight, cap):
    return [w for w in product(*(range(n+1) for n in weight)) if 2<=sum(w)<=cap]


def derivative(monomial):
    col=Counter()
    for site,mult in Counter(monomial).items():
        if sum(site)==1:
            continue
        old=list(monomial)
        old.remove(site)
        for j,n in enumerate(site):
            if n:
                new=list(site)
                new[j]-=1
                profile=tuple(sorted(old+[tuple(new)]))
                col[(j,profile)]+=n*mult
    return col


def test(t,l,cap,weight):
    assert t-2*l>=cap
    m=t+l
    assert m+l<=sum(weight)<=m+(cap-1)*l
    b=len(weight)
    units=[tuple(int(k==j) for k in range(b)) for j in range(b)]
    cols=[]
    rest=[]
    lead=[]
    by_quad=Counter()
    for n in range(l,min(3*l,sum(weight)-m)+1):
        for group in combinations_with_replacement(vectors(weight,cap),n):
            deg=tuple(map(sum,zip(*group)))
            linear=tuple(x-y for x,y in zip(weight,deg))
            if min(linear)<0 or sum(linear)!=m-n:
                continue
            mon=tuple(sorted(group+tuple(units[j] for j,v in enumerate(linear)
                                         for _ in range(v))))
            col=derivative(mon)
            cols.append(col)
            if n>l:
                rest.append(col)
            else:
                # Exactly the derivative from a quadratic, merged with a linear site.
                brief={key:value for key,value in col.items()
                       if sum(sum(w)>1 for w in key[1])==l-1}
                lead.append(brief)
                by_quad[sum(sum(w)==2 for w in group)]+=1
    expected=len(lead)-rank(lead)
    actual=(len(cols)-rank(cols))-(len(rest)-rank(rest))
    assert expected==actual and len(lead)==sum(by_quad.values())
    return len(cols),len(lead),rank(lead),actual


for dim,l,cap in ((2,1,4),(2,2,4),(2,3,3),(3,1,4),(3,2,3)):
    t=cap+2*l
    tot=Counter()
    for d in range(t+2*l,t+l*cap+1):
        for wt in combinations_with_replacement(range(d+1),dim):
            if sum(wt)!=d or dim==3 and wt[0]>2:
                continue
            n,lead,obstruction,lift=test(t,l,cap,wt)
            tot.update(weights=1,columns=n,leading=lead,
                       constraints=obstruction,lifted=lift)
    assert tot['leading']==tot['constraints']+tot['lifted']
    assert min(tot.values())>0
    print("dimension, nonlinear, cap",dim,l,cap,dict(tot))
