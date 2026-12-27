"""Polarize on an evaluation quotient, then test length on the retained side.
All ranks are over Q. Antisymmetrizations are computed by alternating
partial derivatives on ordered homogeneous slots.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import comb, prod
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'height-and-gaps'))
from transfer import monomials, operators, linear_deps, apply, rank
from operators import compositions, insert


def weight_rows(n,h,maxval=None):
    if h==0:
        if not n:
            yield ()
        return
    cap=n if maxval is None else maxval
    for v in range(min(cap,n-h+1),(n+h-1)//h-1,-1):
        for rest in weight_rows(n-v,h-1,v):
            yield (v,)+rest


def highest(profile,mu):
    def raising(key):
        return {k:v for k,v in operators(key).items() if k[0]=='E'}
    return list(linear_deps((k,raising(k)) for k in monomials(profile,mu)))


def split(y,key):
    d,b=key
    for peel in compositions(y,len(d)):
        if all(p<=u for p,u in zip(peel,d)):
            coeff=prod(comb(u,p) for p,u in zip(peel,d))
            yield peel,(tuple(u-p for p,u in zip(peel,d)),b),coeff


def relations(profile,mu):
    # All proper subprofile images are spanned by one insertion.
    for v in sorted(set(profile)):
        residual=list(profile)
        residual.remove(v)
        for k in monomials(tuple(residual),mu):
            yield insert(v,k)


@cache
def alternate(key):
    d,b=key
    h=len(d)
    out=Counter()
    # Equal-degree slots must be averaged, including multiplicities.
    for blocks in permutations(b):
        if list(map(sum,blocks))!=sorted(map(sum,b)):
            continue
        old=(d,)+blocks
        for positions in combinations(range(len(old)),h):
            for perm in permutations(range(h)):
                if any(not old[t][j] for t,j in zip(positions,perm)):
                    continue
                sign=(-1)**sum(i>j for i,j in combinations(perm,2))
                coeff=sign
                ans=list(old)
                for t,j in zip(positions,perm):
                    coeff*=old[t][j]
                    ans[t]=tuple(u-int(r==j) for r,u in enumerate(old[t]))
                out[positions,tuple(ans)]+=coeff
    return {k:v for k,v in out.items() if v}


def test(profile,x,y):
    assert x>=len(profile)+1
    stat=Counter()
    for h in range(1,min(4,len(profile)+1)+1):
        for mu in weight_rows(x+y+sum(profile),h):
            if mu[0]<x+y:
                continue
            H=highest(profile,mu)
            if not H:
                continue
            kernel=list(relations(profile,mu))
            r=rank(kernel)
            dim=rank(kernel+H)-r
            stat['highest']+=len(H)
            stat['removed']+=len(H)-dim
            stat['types']+=1
            # Target modulo all proper subprofiles, applying all
            # alternations of h positions outside the peeled factor.
            formal=[]
            for peel in compositions(y,h):
                rem=tuple(v-p for v,p in zip(mu,peel))
                if min(rem)<0:
                    continue
                for col in relations(profile,rem):
                    z=apply(alternate,col)
                    if z:
                        formal.append({(peel,k):v for k,v in z.items()})
            def matrix(key):
                ans=Counter()
                for peel,c,t in split(y,key):
                    for new,v in alternate(c).items():
                        ans[peel,new]+=t*v
                return dict(ans)
            marked=[apply(matrix,col) for col in H]
            base=rank(formal)
            assert rank(formal+marked)-base==dim
            # Check the old relations land in the new quotient kernel.
            assert rank(formal+[apply(matrix,col) for col in kernel])==base
            stat[h]+=dim
    assert stat['removed']>0
    print('profile',profile,'retained',x,'peeled',y,'types',stat['types'],
          'highest',stat['highest'],'quotient ranks by height',
          [stat[h] for h in range(1,5)])
    assert sum(stat[h] for h in range(1,5))==stat['highest']-stat['removed']
    return stat

if __name__=='__main__':
    total=Counter()
    for profile,x,y in [((1,),2,3),((3,),2,2),((1,2),3,3),
                        ((1,3),3,2),((2,2),3,2),((3,3),3,1),
                        ((1,1,2),4,1),((1,2,3),4,1)]:
        total.update(test(profile,x,y))
    print('all highest dimensions',total['highest'],'removed',
          total['removed'],'retained',sum(total[h] for h in range(1,5)))
    assert total[4] and total[3]
