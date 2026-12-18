"""Compute traces of disjoint minors and two-site operators on actual weight spaces."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod,comb
from pathlib import Path
from functools import cache
import sys
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'balanced-flags'))
from check import pts,info
from blocks import balanced,mult,extensions,pair
assert __debug__


def c(x,l):
    return sum(prod(x[i]+l-k-1 for k,i in enumerate(I)) for I in combinations(range(len(x)),l))


@cache
def union_trace(mu,t,p,q):
    l=len(t)
    a,b=max(p,q),min(p,q)
    minor=joint=total=0
    for alpha,below in extensions(mu,(a,b)).items():
        wt=mult(alpha,t)
        if not wt:
            continue
        m=c(alpha,l)
        assert m<=prod(y+len(mu) for y in mu[:l])
        for k in range(b+1):
            above = extensions(mu,(a+k+1,b-k-1)).get(alpha,0) if k<b else 0
            assert above<=below
            mass=(below-above)*wt
            beta=(a+k,b-k)
            energy=pair(beta,(a,b))
            if mass:
                assert beta[0]-beta[1]<=mu[0]-mu[-1]
            total+=mass
            minor+=mass*m
            joint+=mass*m*energy
            below=above
    assert total==mult(mu,t+(a,b))
    return minor,joint


def main():
    rows=tests=unions=positive=0
    for j in range(4,8):
        for N in range(1,17):
            eta=balanced(N,j)
            d=Q(N,j)
            for x in pts(N,N,j):
                rows+=1
                K=mult(x,eta)
                energy=(j*j-1)*info(x)[3]-sum((u-d)**2 for u in eta)
                for l in range(1,j-1):
                    tests+=1
                    scalar=c(x,l)
                    assert Q(scalar,comb(j,l))>=prod(Q(sum(x[h:]),j-h) for h in range(l))
                    total=0
                    for I in combinations(range(j),l):
                        rest=[i for i in range(j) if i not in I]
                        t=tuple(eta[i] for i in I)
                        partial=[]
                        joint=0
                        for p,q in combinations(rest,2):
                            unions+=1
                            outside=tuple(eta[i] for i in rest if i!=p and i!=q)
                            trace=0
                            for mu,M in extensions(x,outside).items():
                                value,both=union_trace(mu,t,eta[p],eta[q])
                                trace+=value*M
                                joint+=2*both*M
                            partial.append(trace)
                        assert len(set(partial))==1
                        trace=partial[0]
                        total+=trace
                        lost=j*(j-1)-(j-l)*(j-l-1)
                        # A sharper bound using actual spins for the intersecting pairs.
                        loss=sum(Q((eta[i]+eta[h])*(eta[i]+eta[h]+2),4)
                                 for i in range(j) for h in range(j)
                                 if i!=h and (i in I or h in I))
                        assert loss<=lost*(d+2)**2
                        assert max(0,energy-loss)*trace<=joint<=energy*trace
                        positive+=joint>0
                    assert total==K*scalar,(j,x,l,total,K,scalar)
    print('Capelli sums:',rows,'labels,',tests,'orders,',unions,'disjoint choices')
    print('Positive joint traces summed over the complementary pairs:',positive)


if __name__=='__main__':
    main()

