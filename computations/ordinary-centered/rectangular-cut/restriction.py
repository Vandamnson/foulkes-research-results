"""Direct Schur extraction and LR checks for Restriction.md, (1), (2), (4)."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product, permutations
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'two-columns'))
from layers import lr, transpose, subshapes
from sites import weights, mult, multiply
from monomials import sign, partitions, compositions


@cache
def alt(n):
    return [(tuple(v-i for i,v in enumerate(p)),sign(p)) for p in permutations(range(n))]


def skew_mult(w,nu,mu,H,Z):
    assert len(nu)<=H and len(mu)<=Z
    l=nu+(0,)*(H-len(nu))+mu+(0,)*(Z-len(mu))
    return sum(s*t*w[tuple(x+y for x,y in zip(l,a+b))]
               for a,s in alt(H) for b,t in alt(Z))


@cache
def lr_cached(lam,mu,nu):
    return lr(lam,mu,nu)


def rectangles():
    count=positive=0
    for H,Z,R in product([1,2,3],[1,2,3],[2,3,4]):
        for n in range(10):
            for u in range(n+1):
                for rho in partitions(u,H,n):
                    for nu in partitions(n-u,Z,R):
                        phi = tuple(j+R for j in rho+(0,)*(H-len(rho)))+nu
                        for lam in partitions(n,H+Z,n):
                            x=lr_cached(phi,(R,)*H,lam)
                            y=lr_cached(lam,rho,nu)
                            assert x==y
                            count+=1
                            positive+=int(x>0)
    print("Rectangle identity on individual Schur terms",count,"positive",positive)


def pair_weights(H,Z,i,j,n,exterior,transpose_y):
    right=list(compositions(j,Z))
    if transpose_y:
        right=[x for x in right if max(x)<=1]
    alphabet=[x+y for x in compositions(i,H) for y in right]
    choose=combinations if exterior^(transpose_y and j%2==1) else combinations_with_replacement
    return Counter(tuple(map(sum,zip(*mon))) for mon in choose(alphabet,n))


def pairs():
    one=two=nonzero=0
    H=2
    Z=3
    for i,j,n,odd in product(range(3),range(4),range(1,4),[False,True]):
        x=pair_weights(H,Z,i,j,n,odd,False)
        y=pair_weights(H,Z,i,j,n,odd,True)
        for rho in partitions(i*n,H,i*n):
            for nu in partitions(j*n,Z,Z):
                m=skew_mult(x,rho,nu,H,Z)
                assert m==skew_mult(y,rho,transpose(nu),H,Z)>=0
                nonzero+=m>0
                one+=1
    for d,n,odd in product(range(2,5),range(1,4),[False,True]):
        # Test every allocation into two different pairs at the same degree.
        for i,k in combinations(range(d+1),2):
            if d-i>3:
                continue
            A=weights(H+Z,[d]*(n+1),odd)
            split=[multiply(pair_weights(H,Z,i,d-i,n,odd,t),
                            pair_weights(H,Z,k,d-k,1,odd,t)) for t in (False,True)]
            for rho in partitions(i*n+k,H,d*(n+1)):
                for nu in partitions((d-i)*n+d-k,Z,Z):
                    val=skew_mult(split[0],rho,nu,H,Z)
                    assert val==skew_mult(split[1],rho,transpose(nu),H,Z)
                    assert 0<=val<=skew_mult(A,rho,nu,H,Z)
                    two+=1
    print("Pair transposes",one,"positive",nonzero,"same-degree inclusions",two)


def linear_replacement():
    cases=0
    for eta in subshapes((5,4,2)):
        A=max(3,*eta) if eta else 3
        for g in subshapes(eta):
            for d in partitions(sum(eta)-sum(g),3,A):
                if not lr_cached(eta,g,d):
                    continue
                for c in range(A+1):
                    for t in partitions(sum(g)+c,4,A):
                        if not lr_cached(t,g,(c,) if c else ()):
                            continue
                        # Directly test the full product for the largest offered row.
                        big=(A,)+eta
                        ok=False
                        for mid in subshapes(big):
                            if sum(mid)!=sum(t)+sum(d):
                                continue
                            if lr_cached(mid,t,d) and lr_cached(big,mid,(A-c,) if A>c else ()):
                                ok=True
                                break
                        assert ok,(eta,g,d,t)
                        cases+=1
    print("Linear replacements at maximum additional row",cases)


if __name__=="__main__":
    assert __debug__
    rectangles()
    pairs()
    linear_replacement()
