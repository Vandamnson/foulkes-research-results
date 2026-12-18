"""Exact bounds at singleton modes and all Pieri path counts."""
from pathlib import Path
from functools import cache
from math import prod,factorial
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'centered-flags'))
from check import parts,det
assert __debug__


@cache
def corners(lam):
    return tuple(tuple(i for i in lam[:j]+(v-1,)+lam[j+1:] if i)
                 for j,v in enumerate(lam) if j==len(lam)-1 or lam[j+1]<v)


@cache
def count(lam):
    return sum(count(z) for z in corners(lam)) if lam else 1


def transpose(lam):
    return tuple(sum(j>=k for j in lam) for k in range(1,max(lam+(0,))+1))


def path_test():
    p=t=0
    for n in range(15):
        for lam in parts(n,n):
            # Independent tableau value by the product of the hooks.
            conj=transpose(lam)
            f=count(lam)
            assert f==count(conj)
            assert f*prod(v-j+conj[j]-i-1 for i,v in enumerate(lam) for j in range(v))==factorial(n)
            current={lam:1}
            for k in range(n+1):
                assert sum(v*count(rho) for rho,v in current.items())==f
                p+=1
                t+=len(current)
                prev={}
                for rho,val in current.items():
                    for z in corners(rho): prev[z]=prev.get(z,0)+val
                current=prev
    print('Pieri sums:',p,'smaller labels:',t)


def cycle_test():
    # All monomial values are integers after a common scaling. Evaluate
    # the Schur function by Jacobi-Trudi, without permutation characters.
    p=0
    for F in (2,4,8,12):
        W=12**F
        words=[8**i*9**j*12**(F-i-j) for i in range(F+1) for j in range(F-i+1)]
        assert max(words)==W
        G=sum(words)
        h=[1]+[0]*11
        for v in words:
            for j in range(1,len(h)): h[j]+=v*h[j-1]
        for n in range(1,len(h)):
            for lam in parts(n,n):
                f=count(lam)
                value=det([[h[x-i+j] if x-i+j>=0 else 0 for j in range(len(lam))]
                           for i,x in enumerate(lam)])
                bound=prod(G+j*W for j in range(n))-G**n
                assert value>=0 and abs(factorial(n)*value-f*G**n)<=f*bound
                p+=1
    print('Exact singleton estimates:',p)


def choices():
    # Upper counts for all possible prefactor degree lists and site
    # multiplicities for losses through 100, disregarding availability.
    limit=100
    nums=[1]+[0]*limit
    for step in [1,1,1,1,2]+[v for v in range(1,limit+1) for _ in range(v+2)]:
        for i in range(step,limit+1): nums[i]+=nums[i-step]
    assert all(k<=8**i for i,k in enumerate(nums))
    print('First ten positive loss counts:',nums[1:11])


if __name__=='__main__':
    path_test()
    cycle_test()
    choices()
