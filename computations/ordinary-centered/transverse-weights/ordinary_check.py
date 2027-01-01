"""Small actual ordinary multiplicities by two independent weight calculations.

These tests illustrate Section 4 at finite parameters, without applying
the asymptotic theorem. Standard library and exact integer operations.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations,product
from functools import lru_cache
from math import factorial, prod


@lru_cache(None)
def parts(n,h):
    if n==0:
        return ((),)
    return tuple((j,)+tail for j in range(min(n,h),0,-1)
                 for tail in parts(n-j,j))


def z(tau):
    return prod(r**m*factorial(m) for r,m in Counter(tau).items())


@lru_cache(None)
def compositions(n,d):
    if not d:
        return ((),) if not n else ()
    return tuple((j,)+v for j in range(n+1) for v in compositions(n-j,d-1))


def alternant(lam):
    coeff = Counter()
    for pi in permutations(range(len(lam))):
        # Extract lambda+rho after multiplying by det(x_i^(n-1-j)).
        w = tuple(x-i+pi[i] for i,x in enumerate(lam))
        if min(w)<0:
            continue
        inv = sum(x>y for j,x in enumerate(pi) for y in pi[j+1:])
        coeff[tuple(sorted(w,reverse=True))] += (-1)**inv
    return {w:c for w,c in coeff.items() if c}


def via_cycles(a,b,targets):
    # Symmetric powers via the outer cycle type of permutations.
    @lru_cache(None)
    def count(tau,w):
        if not tau:
            return int(not any(w))
        if len(tau)==1:
            return int(all(x%tau[0]==0 for x in w))
        c = tau[0]
        value = 0
        for v in compositions(b,len(w)):
            diff = [x-c*y for x,y in zip(w,v)]
            if min(diff)>=0:
                value += count(tau[1:],tuple(sorted(diff,reverse=True)))
        return value
    result = {}
    for w in targets:
        value = sum(Fraction(count(tau,w),z(tau)) for tau in parts(a,a))
        assert value.denominator==1
        result[w] = int(value)
    return result


def via_multisets(a,b,targets):
    # Multiply the ordinary generating function for one unordered
    # multiset of degree-b monomials, keeping all five variables.
    caps = tuple(map(max,zip(*targets)))
    states = [Counter() for _ in range(a+1)]
    states[0][(0,)*len(caps)] = 1
    for v in compositions(b,len(caps)):
        if any(x>c for x,c in zip(v,caps)):
            continue
        for r in range(1,a+1):
            for w,c in states[r-1].items():
                t = tuple(x+y for x,y in zip(w,v))
                if all(x<=lim for x,lim in zip(t,caps)):
                    states[r][t] += c
    return {w:states[a][w] for w in targets}


@lru_cache(None)
def schur(lam):
    # Weight counts from horizontal-strip branching in the last letter.
    # Retain only weakly decreasing weights, including zeros.
    if len(lam)==1:
        return {lam:1}
    out = Counter()
    for mu in product(*(range(y,x+1) for x,y in zip(lam,lam[1:]))):
        z = sum(lam)-sum(mu)
        for w,c in schur(mu).items():
            if w[-1]>=z:
                out[w+(z,)] += c
    return out


def triangular(weights):
    v = Counter(weights)
    for lam in sorted(weights,reverse=True):
        assert v[lam]>=0
        if v[lam]:
            assert schur(lam)[lam]==1
            for w,c in schur(lam).items():
                if w!=lam:
                    assert w<lam and w in v
                    v[w] -= c*v[lam]
    return v


def main():
    shapes = [(10,10,4,4,2),(8,8,8,4,2),(12,12,4,2,0),(10,10,8,2,0)]
    rows = [alternant(lam) for lam in shapes]
    targets = sorted(set().union(*rows))
    all_weights = [p+(0,)*(5-len(p)) for p in parts(30,30) if len(p)<=5]
    pairs = []
    for a,b in [(5,6),(6,5)]:
        first = via_cycles(a,b,all_weights)
        second = via_multisets(a,b,targets)
        assert all(first[w]==second[w] for w in targets)
        mult = triangular(first)
        pairs.append([sum(second[w]*c for w,c in row.items()) for row in rows])
        assert pairs[-1]==[mult[lam] for lam in shapes]
    print("Triangular Schur extraction at all",len(all_weights),"partitions of length at most 5")
    print("Agreement of cycle and multiset counts on",len(targets),"weights in each orientation")
    print("a b diagram S T")
    for lam,s,t in zip(shapes,*pairs):
        assert 0<s<=t
        print(5,6,lam,s,t)


if __name__=="__main__":
    main()
