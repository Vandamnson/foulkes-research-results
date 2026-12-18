"""Exact Taylor comparison between signed letters and the simplex integral."""
from pathlib import Path
from itertools import product
from math import factorial as fact,prod
from fractions import Fraction as Q
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'linear-tails'))
from moments import moments,contents,part
assert __debug__


@cache
def simplex(v,T,mu,end):
    M=len(v)
    r=len(T)
    ans=[Q(0) for _ in range(end+1)]
    # Each factor is L(e^{x w y}) - sum_j t_j e^{x w b_j}.
    # L has mass 2 at 1 and -1 at 2.
    for labels in product(range(r+1),repeat=M):
        missing=labels.count(0)
        scale=Q((-1)**(M-missing)*fact(M+r),fact(M)*fact(M-missing+r))
        scale*=prod(fact(labels.count(j)) for j in range(1,r+1))
        for y in product(*[((1,2) if not z else (T[z-1],)) for z in labels]):
            mult=prod((2 if b==1 else -1) for b,z in zip(y,labels) if z==0)
            t=sum((u-mu)*a for u,a in zip(v,y))
            p=mult*scale
            for k in range(end+1):
                ans[k]+=p
                p*=t
    return ans


def run():
    tests=above=oversize=0
    for M in (1,2,3,4):
        for T in [(-1,1),(0,)]:
            for m in range(6):
                for shape in part(m,m):
                    if len(shape)>M+1: continue
                    mu=Q(m,M+len(T))
                    lhs=moments(shape,M,T,mu,M+2)
                    rhs=[Q(0) for i in range(M+3)]
                    for v,c in contents(shape,M).items():
                        t=simplex(tuple(sorted(v)),T,mu,M+2)
                        for j,x in enumerate(t): rhs[j]+=c*x
                    assert lhs[:M+1]==rhs[:M+1],(M,T,m,shape,lhs,rhs)
                    tests+=M+1
                    above+=int(lhs[M+1:]!=rhs[M+1:])
                    oversize+=int(len(shape)>M)
    print('Exact simplex moments through rank:',tests,'oversize shapes:',oversize)
    print('Different higher moments:',above)
    assert above


if __name__=='__main__':
    run()

