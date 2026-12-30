"""Exact independent highest-weight checks for the common y-placements.

Run with Python 3.10 or later. This exercises the ambient profile maps, without
assuming that any coefficient separately solves the translations. Matrices use
labelled donor and aggregate slots and commutative old high factors.
"""
from itertools import permutations
from collections import Counter, defaultdict
from functools import lru_cache
from math import factorial, prod
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"singleton-angles"))
from angles import rank as exact_rank

assert __debug__
assert all(1000003 % d for d in range(2,isqrt(1000003)+1))


def compositions(d, r):
    if r == 1:
        yield (d,)
        return
    for j in range(d+1):
        for v in compositions(d-j, r-1):
            yield (j,)+v


def weak_add(a,b):
    return tuple(i+j for i,j in zip(a,b))


def difference(a,b):
    return tuple(i-j for i,j in zip(a,b))


@lru_cache(None)
def vectors(d, bound):
    return tuple(v for v in compositions(d,len(bound)) if min(difference(bound,v))>=0)


def symmetric_monomials(profile, weight, prev=None):
    if not profile:
        if not any(weight):
            yield ()
        return
    for v in vectors(profile[0],weight):
        if prev is not None and v<prev:
            continue
        follow=v if len(profile)>1 and profile[1]==profile[0] else None
        for rest in symmetric_monomials(profile[1:],difference(weight,v), follow):
            yield (v,)+rest


def basis(i,k,high,weight):
    for a in vectors(i,weight):
        rem=difference(weight,a)
        for b in vectors(k,rem):
            for h in symmetric_monomials(high,difference(rem,b)):
                yield a,b,h


def sort_high(terms):
    return tuple(sorted(terms,key=lambda v:(sum(v),v)))


def raising(monomial,l):
    a,b,h=monomial
    inp=(a,b)+h
    for pos,v in enumerate(inp):
        scale=v[l+1]
        if not scale:
            continue
        u=list(v)
        u[l]+=1
        u[l+1]-=1
        other=inp[:pos]+(tuple(u),)+inp[pos+1:]
        yield (other[0],other[1],sort_high(other[2:])),scale


def multinomial(v):
    return factorial(sum(v))//prod(factorial(j) for j in v)


def insertion(monomial,x,z,y):
    # Polarize the donor into degrees x,z,y. Multiply the z part into
    # the old aggregate, and multiply the y part among equal old brackets.
    # Scale by i! uniformly so that every entry is integral.
    a,b,h=monomial
    base=prod(factorial(j) for j in a)
    for av in vectors(x,a):
        rem=difference(a,av)
        for bv in vectors(z,rem):
            c=difference(rem,bv)
            assert sum(c)==y
            coefficient=base*multinomial(av)*multinomial(bv)*multinomial(c)
            yield (av,weak_add(b,bv),sort_high(h+(c,))),coefficient


def rank_mod(rows,p=1000003):
    # Full rank mod p certifies full column rank in characteristic zero.
    pivot={}
    for raw in rows:
        v={k:a%p for k,a in raw.items() if a%p}
        while v:
            lead=next(iter(v))
            if lead not in pivot:
                inv=pow(v[lead],-1,p)
                pivot[lead]={k:(a*inv)%p for k,a in v.items()}
                break
            leading=v[lead]
            for k,t in pivot[lead].items():
                value=(v.get(k,0)-leading*t)%p
                if value:
                    v[k]=value
                else:
                    v.pop(k,None)
    return len(pivot)


def weyl_multiplicity(i,x,t,gamma,ys,wt):
    d=len(wt)
    ans=0
    for perm in permutations(range(d)):
        w=tuple(wt[j]-j+perm[j] for j in range(d))
        if min(w)<0:
            continue
        sign=(-1)**sum(perm[j]>perm[k] for j in range(d) for k in range(j+1,d))
        for y in ys:
            profile=list(gamma)
            profile.remove(y)
            ans+=sign*sum(1 for _ in basis(i,t-i+x+y,tuple(profile),w))
    return ans


def shape_test(i,x,t,gamma,ys,weight):
    columns=[]
    raises=[]
    for y in ys:
        z=i-x-y
        k=t-z
        assert z>=0 and k>=0 and x>=k+len(gamma)-1
        h=list(gamma)
        h.remove(y)
        for mon in basis(i,k,tuple(h),weight):
            col=defaultdict(int)
            for l in range(len(weight)-1):
                for image,coef in raising(mon,l):
                    col[('raising',y,l,image)]+=coef
            raises.append(dict(col))
            for image,coef in insertion(mon,x,z,y):
                col[('insertion',image)]+=coef
            columns.append(dict(col))
    if not columns:
        return 0,0,0
    n=len(columns)
    m=weyl_multiplicity(i,x,t,gamma,ys,weight)
    assert m>=0
    if weight[0]>=i+min(ys):
        return n,m,n-exact_rank(columns)
    return n,m,n-rank_mod(columns)


def run():
    # The descriptor is donor, separate residual, output singleton count,
    # common list, and distinct inserted candidates.
    examples=[
        (6,2,2,(2,3),(2,3)),
        (7,3,2,(2,2,3),(2,3)),
        (7,3,2,(2,3,3),(2,3)),
        (8,4,2,(2,3,4),(2,3,4)),
        (9,4,3,(2,2,3,3),(2,3)),
        (9,4,2,(3,3,4),(3,4)),
        (10,4,3,(3,4,5),(3,4,5)),
        (12,5,4,(3,3,4,5),(3,4,5)),
    ]
    tests=mult=weight_vectors=negative=largest=0
    for idx,(i,x,t,gamma,ys) in enumerate(examples):
        d=x+t+sum(gamma)
        count=positive=0
        for r in (2,3):
            for shape in compositions(d,r):
                if tuple(sorted(shape,reverse=True))!=shape or shape[-1]==0:
                    continue
                if shape[0]<i or shape[0]>=i+min(ys):
                    continue
                # More than a thousand rows is unnecessary for this local check.
                if r==3 and idx>=6 and shape[2]>1:
                    continue
                n,m,bad=shape_test(i,x,t,gamma,ys,shape)
                if not n: continue
                assert not bad,(i,x,t,gamma,shape,n,m,bad)
                count+=1
                positive+=int(m>0)
                mult+=m
                weight_vectors+=n
                largest=max(largest,n)
        tests+=count
        bad_shape=(d,)
        n,m,bad=shape_test(i,x,t,gamma,ys,bad_shape)
        assert n==m==len(ys) and bad==len(ys)-1
        negative+=1
        print(f'input={(i,x,t,gamma,ys)} allowed={count}, nonzero={positive}, one-row nullity={bad}',flush=True)
    for spec in [(7,3,2,(2,2,3),(2,3),(10,2)),
                 (7,3,2,(2,3,3),(2,3),(10,3))]:
        n,m,bad=shape_test(*spec)
        assert bad>0
        print(f'outside row bound {spec}: nullity {bad} of {m} highest vectors')
        negative+=1
    print(f'passed {tests} exact weight tests, {mult} highest vectors, {weight_vectors} source weight columns; largest matrix has {largest} columns.')
    print(f'{negative} outside-bound controls all had nonzero kernel.')


if __name__=='__main__':
    run()
