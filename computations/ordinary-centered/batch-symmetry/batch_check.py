"""Enumerate tensor permutations and compare the two stages of the wreath averages."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import permutations,product
from math import factorial as fac,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'common-roots'))
from full import chi,classes
from cluster import parts


def cycles(p):
    bag=set(range(len(p)))
    answer=[]
    while bag:
        i=min(bag)
        a=[]
        while i in bag:
            bag.remove(i)
            a.append(i)
            i=p[i]
        answer.append(a)
    return answer


def sorted_type(lengths):
    return tuple(sorted(lengths,reverse=True))


def cycle_type(p):
    return sorted_type(map(len,cycles(p)))


@cache
def wreath(k,d):
    leaves=list(permutations(range(k)))
    counts={}
    for pi in permutations(range(d)):
        internal=Counter()
        for maps in product(leaves,repeat=d):
            direct=tuple(pi[i]*k+maps[i][j] for i in range(d) for j in range(k))
            shape=cycle_type(direct)
            computed=[]
            length=0
            for orbit in cycles(pi):
                t=len(orbit)
                v=tuple(range(k))
                for b in orbit:v=tuple(maps[b][j] for j in v)
                c=cycle_type(v)
                computed.extend(t*r for r in c)
                length+=k*(t-1)+k-len(c)
            assert sorted_type(computed)==shape
            assert length==k*d-len(shape)
            internal[shape]+=1
        # Check the average for a given block permutation directly at a rational point.
        beta=Q(1,128*k)
        value=sum(c*beta**(k*d-len(u)) for u,c in internal.items())/fac(k)**d
        prob=prod(1+j*beta for j in range(k))/fac(k)
        assert value==prod(beta**(k*(len(orbit)-1))*prob for orbit in cycles(pi))
        counts[pi]=internal
    return counts


def combined(A,B):
    out=Counter()
    for u,x in A.items():
        for v,y in B.items():out[sorted_type(u+v)]+=x*y
    return out


def aggregate(k,d):
    bag=Counter()
    for v in wreath(k,d).values():bag.update(v)
    assert sum(bag.values())==fac(k)**d*fac(d)
    return bag


def mean(nu,A,tail):
    num=sum(x*chi(nu,sorted_type(r+tail)) for r,x in A.items())
    quo,rem=divmod(num,sum(A.values()))
    assert not rem
    return quo


def run(prev,k,d,f):
    before=Counter({():1}) if not prev else aggregate(*prev)
    n=(prod(prev) if prev else 0)+k*d+f
    full=combined(before,aggregate(k,d))
    raw={pi:combined(before,v) for pi,v in wreath(k,d).items()}
    idp=tuple(range(d))
    fixed=(1,)*f
    nontriv=zeros=signed=checks=0
    a0=a1=a2=a3=0
    # Verify conditional trace and induction to the remaining S_f, including zeros.
    for nu in parts(n):
        orig=chi(nu,(1,)*n)
        current=mean(nu,before,(1,)*(k*d+f))
        traces={pi:mean(nu,C,fixed) for pi,C in raw.items()}
        inside=traces[idp]
        end=mean(nu,full,fixed)
        assert sum(traces.values())==fac(d)*end
        assert 0<=end<=inside<=current<=orig
        for pi,value in traces.items():
            assert abs(value)<=inside
            signed+=value<0
            checks+=1
        if current:
            nontriv+=1
            zeros+=end==0
        vals=[mean(nu,full,u) for u,z in classes(f)]
        recovered=0
        for rho in parts(f):
            m=sum(Q(x*chi(rho,u),z) for x,(u,z) in zip(vals,classes(f)))
            assert m.denominator==1 and m>=0
            if m:assert all(j<len(nu) and r<=nu[j] for j,r in enumerate(rho))
            recovered+=m*chi(rho,fixed)
        assert recovered==end
        a0+=orig*orig
        a1+=orig*current
        a2+=orig*inside
        a3+=orig*end
    # Independently check induced dimensions from the regular character.
    assert a0==fac(n)
    assert a1*sum(before.values())==a0
    assert a2*fac(k)**d==a1
    assert a3*fac(d)==a2
    print('prev',prev,'batch',(k,d),'free',f,'checks',checks,
          'nonzero prior',nontriv,'zero final among these',zeros,'negative traces',signed)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    cases=[(2,2),(2,3),(2,4),(3,2),(3,3),(4,2)]
    print('tensor permutations',sum(sum(sum(v.values()) for v in wreath(k,d).values())
                                    for k,d in cases))
    for k,d in cases:run(None,k,d,3)
    run((2,2),2,3,3)
    run((2,2),3,2,3)
    run((3,2),2,2,2)

