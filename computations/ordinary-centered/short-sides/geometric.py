"""Exact power-sum calculations for the cancellation of the binary cap."""
from fractions import Fraction as F
from collections import Counter
from functools import cache
from itertools import product
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import classes,chi
assert __debug__
D=7
one={():F(1)}


def times(a,b):
    result=Counter()
    for p,u in a.items():
        for q,v in b.items():
            if sum(p)+sum(q)<=D:
                result[tuple(sorted(p+q,reverse=True))]+=u*v
    return {p:u for p,u in result.items() if u}


def add(*terms):
    ans=Counter()
    for f,c in terms:
        for p,v in f.items():
            ans[p]+=v*c
    return {p:u for p,u in ans.items() if u}


def exp_power(a):
    # exp(sum a[j] p_j/j)
    out={}
    for t in range(D+1):
        for p,z in classes(t):
            v=F(1,z)
            for j in p:
                v*=a[j]
            if v:
                out[p]=v
    return out


def test(x,d,tally):
    H=lambda k:sum(x**j for j in range(k+1))
    K=exp_power([1]*(D+1))
    ratio=exp_power([x**(-j)-1 for j in range(D+1)])
    inv=exp_power([-1]*(D+1))
    assert times(inv,K)==one
    W={p:t*(x**(d+1-sum(p))-1) for p,t in K.items() if sum(p)>d+1}
    T={p:v*H(d-sum(p)) for p,v in K.items() if sum(p)<=d}
    target=add((one,1),(ratio,-x**(d+1)),(times(inv,W),1))
    assert add((times(T,inv),1-x))==target
    if W:
        assert add((one,1),(ratio,-x**(d+1)))!=target
    tally["nonempty tail corrections"]+=int(bool(W))
    nominal=one
    free=one
    for l in range(1,6):
        nominal=times(nominal,T)
        free=times(free,add((K,H(d))))
        out=Counter()
        # Expand the two complete series and restore the marked p_1 weight.
        for j in range(l+1):
            w=one
            for r in range(l-j):
                w=times(w,W)
            if not w:
                continue
            for t in range(j+1):
                tau=j-t+t/x
                scaled=[0,1]+[j-t+t/x**v for v in range(2,D+1)]
                tail=exp_power(scaled)
                restored={p:b*tau**p.count(1) for p,b in tail.items()}
                coef=(-x**(d+1))**t*factorial(l)/(factorial(t)*factorial(j-t)*factorial(l-j))
                out=add((out,1),(times(restored,w),coef))
        assert out==add((nominal,(1-x)**l))
        for m in range(D+1):
            for g,z in classes(m):
                def schur(f):
                    return sum(chi(g,p)*v for p,v in f.items() if sum(p)==m)
                v=schur(nominal)
                assert schur(out)==(1-x)**l*v
                tally["Schur comparisons"]+=1
                tally["changed by cap"]+=int(v!=schur(free))
        tally["polynomial comparisons"]+=1
        tally["zero scalar"]+=int(H(d)==0)


if __name__=="__main__":
    tally=Counter()
    for x,d in product([F(-1),F(-2,3),F(1,3),F(99,100)],range(D+1)):
        test(x,d,tally)
    for key in sorted(tally):
        print(key,tally[key])
    assert min(tally.values())>0
