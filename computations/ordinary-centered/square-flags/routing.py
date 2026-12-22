"""Recheck one singular line by literal column transfers, with no power-sum expansion."""
from deform import highest,split,prod,factorial,Q,product,fact
from square import reduce_column,linear_combination
from collections import Counter
from math import gcd
assert __debug__
def lower(v,u):
    out=Counter()
    for m,c in v.items():
        for i,x in enumerate(m):
            z=(x[0]+sum(u),)+tuple(p-q for p,q in zip(x[1:],u))
            if min(z)<0:continue
            out[tuple(sorted(m[:i]+(z,)+m[i+1:],reverse=True))]+=Q(c*fact(x),fact(z))
    return {m:c for m,c in out.items() if c}

def inner(v,g):
    return sum(Q(c*g.get(m,0)*fact(Counter(m).values())*prod(map(fact,m)),factorial(len(m))) for m,c in v.items())

def main():
    P=(7,2,2)
    d=sum(P)
    _,basis=highest(5,5,(25-d,)+P)
    bank={}
    K=[]
    for j,v in enumerate(basis):
        z=reduce_column(bank,split(v),{j:1})
        if z:K.append(linear_combination(basis,z))
    v,=K
    assert not split(v)
    g=gcd(*v.values())
    v={m:c//g for m,c in v.items()}
    totals=Counter()
    individual={}
    for u in product(*(range(t+1) for t in P)):
        k=sum(u)
        if k==0 or k>5:continue
        f=lower(v,u)
        if f:
            individual[u]=(-1)**(d-k)*inner(split(f),f)
            totals[k]+=Q(factorial(k-1),fact(u))*individual[u]
    print('block',(25-d,)+P,'basis',len(basis),'kernel',len(K),'primitive entries',len(v))
    for k,c in sorted(totals.items()):
        print('order',k,c)
    print('sum',sum(totals.values()),'negative singleton term',-totals[1],flush=True)
    assert totals[1] and sum(totals.values())
    # The ratio is independent of the generator of the null line.
    from pathlib import Path
    t=Path(__file__).with_name('detectors.txt').read_text().splitlines()
    assert Q(sum(totals.values()),-totals[1])==Q(int(t[1].split()[-1]),int(t[2].split()[-1]))
    for u,j in [((1,0,0),3),((0,2,0),7)]:
        assert Q(individual[u],-totals[1])==Q(int(t[3].split()[j]),int(t[2].split()[-1]))
        print('fixed shift',u,individual[u])
    print('three ratios agree with determinant derivatives')
if __name__=='__main__':
    main()
