"""Exact rank of the centered restriction, including the actual capped source.

Use the averages (over all site permutations) of ordinary monomials.
Translations and adjacent raising derivations are sparse on this basis.
After restriction, reduce the images by the ideal of the row sums in the
symmetric subring on a sites. All ranks are over the rationals.
"""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, lcm
from pathlib import Path
from runpy import run_path

assert __debug__
pleth = run_path(str(Path(__file__).resolve().parents[1]/"linear-output"/"characters.py"))["pleth"]


def change(v, i, r):
    return v[:i]+(v[i]+r,)+v[i+1:]


def monomials(n, tail, cap):
    # Sorted lists of the nonconstant site powers, greatest first.
    factors = [w for w in product(*(range(t,-1,-1) for t in tail)) if 0<sum(w)<=cap]

    @cache
    def visit(left, deg, first):
        if not any(deg):
            return ((),)
        if not left or sum(deg)>left*cap:
            return ()
        words = []
        for i in range(first, len(factors)):
            w = factors[i]
            remaining = tuple(t-k for t,k in zip(deg,w))
            if min(remaining)>=0:
                for u in visit(left-1, remaining, i):
                    words.append((w,)+u)
        return tuple(words)

    result = visit(n, tail, 0)
    visit.cache_clear()
    return result


def replace_one(word, i, new):
    z = word[:i]+word[i+1:]+((new,) if any(new) else ())
    return tuple(sorted(z, reverse=True))


def equations(word):
    result = Counter()
    for i, w in enumerate(word):
        for j, power in enumerate(w):
            if power:
                deriv = change(w,j,-1)
                result[0,j,replace_one(word,i,deriv)] += power
                if j:
                    result[1,j,replace_one(word,i,change(deriv,j-1,1))] += power
    return result


insert = run_path(str(Path(__file__).resolve().parents[1]/"growing-row-sum"/
                      "growing_restriction.py"))["insert"]


def highest(n, tail, cap):
    basis = {}
    for word in monomials(n, tail, cap):
        row = {(0,i,j,p): v for (i,j,p),v in equations(word).items()}
        row[1,word] = 1
        insert(basis,row)
    answer = [{w:v for (i,w),v in f.items()} for p,f in basis.items() if p[0]==1]
    assert len(answer) == pleth(n,cap,(n*cap-sum(tail),)+tail,False)
    return answer


def relations(n, tail):
    basis = {}
    for j in range(len(tail)):
        for w in monomials(n, change(tail,j,-1), sum(tail)):
            row = Counter()
            if len(w)<n:
                one = change((0,)*len(tail),j,1)
                row[tuple(sorted(w+(one,),reverse=True))] += n-len(w)
            for i,v in enumerate(w):
                row[replace_one(w,i,change(v,j,1))] += 1
            insert(basis,row)
    return basis


def restrict(f, a, b):
    # Probability that all s occupied sites remain, up to common scaling.
    d = lcm(*(comb(b,s) for s in range(a+1)))
    return {w:v*comb(a,len(w))*(d//comb(b,len(w))) for w,v in f.items() if len(w)<=a}


def example(H, q, g, p):
    a, b = H+q, H+q+g
    tail = (q+p,)+(q,)*(H-1)
    S = highest(a,tail,b)
    T = highest(b,tail,a)
    base = relations(a,tail)
    n = len(base)
    separate = base.copy()
    for f in S:
        insert(separate,f)
    assert len(separate) == n+len(S)
    for f in T:
        insert(base,restrict(f,a,b))
    rank = len(base)-n
    for f in S:
        insert(base,f)
    missed = len(base)-n-rank
    assert 1<=missed<=len(S)
    print(a,b,(a*b-sum(tail),)+tail,len(S),len(T),rank,len(S)-missed,missed,flush=True)


if __name__=="__main__":
    print("a b partition S T restriction-rank intersection missing")
    for case in [(2,2,1,6),(2,2,2,6),(2,2,2,8),(2,2,3,6),(2,3,1,5),(3,2,1,8)]:
        example(*case)
