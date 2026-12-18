"""Exact ordinary multiplicities at ties, compared to the square derivative."""
from math import log1p,fsum,exp
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'binary-asymptotics'))
from coefficients import weyl_table
assert __debug__


def solve(t):
    # Count one and mean secondary weight t on an interval with zero tilt.
    low,high=0.,0.8
    for _ in range(55):
        y=(low+high)/2
        powers=[y**i for i in range(160)]
        l,r=0.,0.5
        for _ in range(55):
            z=(l+r)/2
            if fsum(z*v/(1-z*v) for v in powers)<1: l=z
            else: r=z
        mean=fsum(i*z*v/(1-z*v) for i,v in enumerate(powers))
        if mean<t: low=y
        else: high=y
    assert abs(mean-t)<1.e-12 and powers[-1]<1.e-24
    return z,y,z*exp(-fsum(log1p(-z*v) for v in powers))


def central(n,f,tails):
    m=max(map(sum,tails))
    out=[]
    for nu,v in weyl_table(n,f,tails):
        assert (n*f-sum(nu))%2==0
        i=m+(n*f-sum(nu))//2
        out.append(v[i]-v[i-1])
    return out


def run():
    z,y,ratio=solve(1/3)
    print('Count radius %.9f, secondary radius %.9f, predicted S/T %.9f'%(z,y,ratio))
    print('a  tail below first two rows  S  T  S/T')
    for a in (6,12,18,24,30,36):
        tails=[(a//3,),(a//3,1,1)]
        S=central(a,a+1,tails)
        T=central(a+1,a,tails)
        for nu,s,t in zip(tails,S,T):
            assert 0<=s<=t and t>0
            print(a,nu,s,t,'%.9f'%(s/t),flush=True)


if __name__=='__main__':
    run()

