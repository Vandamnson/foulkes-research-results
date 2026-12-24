"""Ordinary cycle traces versus the price test, including tied price blocks."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-deviations"))
from exact import reference
assert __debug__


def dot(p,u):
    return sum(x*y for x,y in zip(p,u))


@cache
def level(H,p):
    axes=range(len(p))
    ordered=sorted((dot(p,u),u) for u in product(range(H),repeat=len(p)))
    c=ordered[H-1][0]
    cheap=[u for price,u in ordered if price<c]
    shell=[u for price,u in ordered if price==c]
    weights=Counter(tuple(sum(v[i] for v in cheap+list(T)) for i in axes)
                    for T in combinations(shell,H-len(cheap)))
    weyl=Counter()
    for pi in permutations(axes):
        if all(p[i]==p[pi[i]] for i in axes):
            sign=(-1)**sum(pi[i]>pi[j] for i,j in combinations(axes,2))
            for v,m in weights.items():
                weyl[tuple(v[i]+i-pi[i] for i in axes)]+=sign*m
    return c,sum(price for price,u in ordered[:H]),weights,weyl


@cache
def multiplicity(mu,n,f):
    lam=(n*f-sum(mu),)+mu
    assert lam[0]>=lam[1]
    return reference(lam,n,f)


def main():
    counts=Counter()
    boundary=[]
    cancelled=0
    for p in ((1,),(1,1),(1,Q(3,2)),(1,2),(1,1,1),(1,1,2),(1,2,2),(1,2,3)):
        k=len(p)+1
        for H in range(k,7):
            c,omega,raw,exact=level(H,p)
            for u in combinations_with_replacement(range(8),k-1):
                M=u[::-1]
                mu=tuple(x+1 for x in M)+(1,)*(H-k)
                if sum(mu[1:])>11:
                    continue
                E=dot(p,M)-omega
                for a in range(H,H+3):
                    b=a+1
                    if a*b-sum(mu)<mu[0] or E>a-H+1:
                        continue
                    s=multiplicity(mu,a,b)
                    t=multiplicity(mu,b,a)
                    if E==a-H+1:
                        base=tuple(tuple(int(i==j) for i in range(k-1))
                                   for j,x in enumerate(p) if x==1)
                        gain=0
                        for extra in combinations_with_replacement(base,a-H+1):
                            v=tuple(x-sum(y[i] for y in extra)
                                    for i,x in enumerate(M))
                            gain+=exact[v]
                        loss=int(c==H-1 and sum(M[1:])==0)
                        assert gain-loss==t-s>=0,(mu,p,gain,loss,s,t)
                        if loss:
                            assert gain==1
                            cancelled+=1
                        counts["first gap"]+=1
                        if s!=t:
                            boundary.append((a,b,mu,tuple(map(str,p)),s,t))
                        continue
                    assert s==t and a>c+E, (a,b,p,mu,E,s,t)
                    if E<0:
                        counts["negative"]+=1
                        assert s==0
                    elif E==0:
                        counts["saturated"]+=1
                        assert s==exact[M],(H,M,p,s,exact[M])
                        counts["positive saturated"]+=int(s>0)
                        counts["raw failed"]+=int(s!=raw[M])
                    else:
                        counts["interior"]+=1
                        counts["fractional"]+=int(E!=int(E))
                    if a*a-sum(mu)>=mu[0]:
                        assert multiplicity(mu,a,a)==s
                    if E>=0:
                        n=H+int(E)
                        f=int(c+E)+1
                        if n*f-sum(mu)>=mu[0]:
                            assert multiplicity(mu,n,f)==s
                            counts["cutoff"]+=1
    assert all(counts[x] for x in ("saturated","negative","raw failed","fractional"))
    print("price and shape tests",sorted(counts.items()))
    print("distinct cycle calculations",multiplicity.cache_info().currsize)
    print("strict inequalities at E=a-H+1",len(boundary),"cancelled",cancelled)
    assert cancelled and boundary
    if boundary:
        print("first a b mu prices S T",boundary[0])


if __name__=="__main__":
    main()
