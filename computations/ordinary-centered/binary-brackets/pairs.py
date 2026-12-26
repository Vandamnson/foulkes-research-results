"""Exact tests of the ground matrix formula and the exceptional linear mode."""
from itertools import product
from collections import defaultdict
from collections import Counter
assert __debug__


def harmonic():
    # x,y,z,w have indices 0,1,2,3. Scalar negative direction by polarization.
    # The leading symbol of [a b c X] is recorded after one differentiation.
    total=0
    for u,r,z,w in product(range(2),range(2),range(2,4),range(2,4)):
        ordinary=((3,(u,u),(u,z,w)),(-1,(z,w),(u,u,u)))
        replace=((3,(u,u),(u,r,w)),(-1,(r,w),(u,u,u)),(-3,(u,r),(u,u,w)))
        for terms in (ordinary,replace):
            for j in range(4):
                diff=Counter()
                for mult,ground,cubic in terms:
                    for k,c in enumerate(cubic):
                        if c!=j: continue
                        factors=[tuple(sorted(ground)),tuple(sorted(cubic[:k]+cubic[k+1:]))]
                        if any(i<2<=l for i,l in factors): continue
                        diff[tuple(sorted(factors))]+=mult
                assert not any(diff.values())
                total+=1
    return total


# Laurent polynomials in q, at Q=diag(1,q). A second basis is unnecessary
# because the two letters in the degenerating frame are arbitrary.
def plus(*terms):
    out=defaultdict(int)
    for term in terms:
        for i,a in term.items():
            out[i]+=a
    return {i:a for i,a in out.items() if a}


def times(*terms):
    out={0:1}
    for term in terms:
        nxt=defaultdict(int)
        for i,a in term.items():
            for j,b in out.items():
                nxt[i+j]+=a*b
        out=nxt
    return plus(out)


def pair(flag,mask,u,v):
    # z,w stand for independent singletons. Evaluate a multilinear functional
    # on each slot before and after the optional Q(core, replacement) term.
    raw=[]
    new=[]
    for (a,b),scale,seed,apply in zip(((2,3),(5,7)),(11,19),(13,23),mask):
        raw.append({0:seed-a*scale,-1:-b*(scale+1)})
        new.append(({0:scale-apply*u},{0:scale+1,1:-apply*v}))
    W={0:17-2*5,-1:-3*7}
    correction=plus(*(times(W,{-j:flag},new[0][j],new[1][j]) for j in range(2)))
    return plus(times(*raw),correction)


if __name__=="__main__":
    print(harmonic(),"linear-mode contraction tests")
    count=0
    for mask in product((0,1),repeat=2):
        for u,v in product(range(-4,5),repeat=2):
            out=pair(1,mask,u,v)
            assert min(out,default=0)>=-1
            assert min(pair(0,mask,u,v))==-2
            assert min(pair(-1,mask,u,v))==-2
            count+=1
    print(count,"pair tests with at most a simple pole")
    print(2*count,"omitted or reversed corrections with a double pole")
