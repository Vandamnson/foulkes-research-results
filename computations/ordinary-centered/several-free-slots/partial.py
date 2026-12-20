"""Rational column checks of the partial-extraction lemma with a nonempty receiver."""
from collections import defaultdict,Counter
from itertools import product
from math import prod,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"alternating-recovery"))
from operators import rank,powers,steps,weight,add
assert __debug__


def column(M,q):
    # First component is the initially filled receiver.
    C=Counter()
    for i,S in enumerate(M):
        for j in range(1,len(S)):
            if S[j]:
                n=list(S)
                n[j-1]+=1
                n[j]-=1
                C[j,M[:i]+(tuple(n),)+M[i+1:]]+=S[j]
    for tup in product(*(steps(S,q) for S in M[1:])):
        Y,R,v=zip(*tup)
        C[0,(add(M[0],weight(Y)),)+R]+=prod(v)
    return C


def run(r,d,q,h):
    n=min(d)
    k=min(len(d),1+(n-r)//q)
    assert 1<=k and r+(k-1)*q<=n
    sets=defaultdict(list)
    for M in product(*(powers(h,i) for i in (r,)+d)):
        wt=weight(M)
        if sorted(wt,reverse=True)==list(wt):
            sets[wt].append(M)
    cols=bad=null=0
    for wt,G in sets.items():
        ok=[]; excluded=[]
        for M in G:
            first=sorted(v[0] for v in M[1:])
            target=excluded if any(first[i-1]>=r+i*q for i in range(1,k+1)) else ok
            target.append(column(M,q))
        s=rank(ok)
        assert rank(ok+excluded)==s+len(excluded)
        if len(ok)>s:
            assert all(sum(wt[1:i+1])>=i*(n+1-r)-q*comb(i+1,2) for i in range(1,k+1))
        cols+=len(G)
        bad+=len(excluded)
        null+=len(ok)-s
    print("r donors q letters",r,d,q,h,"dominant columns excluded nullity",cols,bad,null,flush=True)


if __name__=="__main__":
    for args in [(1,(2,2,3),1,3),(2,(3,3,4),1,2),(2,(4,4,5),1,2),
                 (1,(3,4,4),2,2),(2,(4,4,4),2,2),(3,(5,5,6),2,2),
                 (1,(3,4),2,3),(2,(4,4),2,3),(2,(8,9),6,2)]:
        run(*args)
