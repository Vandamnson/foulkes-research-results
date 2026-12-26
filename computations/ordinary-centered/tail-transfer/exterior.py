"""Apply Y contractions to a volume and four pair sites before sorting."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from math import factorial
from random import Random


def crossing(seq):
    return (-1)**sum(a>b for a,b in combinations(seq,2))


def hit(sites,r=0):
    q=len(sites[0])+r-sum(len(w)==1 for w in sites[1:])
    if r==q:
        if any(len(A)>1 for A in sites[1:]): return Counter()
        letters=[A[0] for A in sites[1:]]
        if len(set(letters))!=4: return Counter()
        return Counter({(sites[0],tuple(sorted(letters))):crossing(letters)})
    out=Counter()
    for k,A in enumerate(sites):
        degree=len(A)-1
        if r not in A or not degree or (k==0 and degree==3): continue
        loc=A.index(r)
        c=degree*(-1)**(sum(map(len,sites[:k]))+loc)
        new=sites[:k]+(A[:loc]+A[loc+1:],)+sites[k+1:]
        for pos,v in hit(new,r+1).items(): out[pos]+=v*c
    return out


def test(q):
    rng=Random(q+21)
    basis=tuple(range(q))
    pairs=list(combinations(basis,2))
    if q<=6: words=list(combinations_with_replacement(pairs,4))
    else: words=[tuple(sorted(rng.choices(pairs,k=4))) for _ in range(500)]
    nz=0
    for w in words:
        # Independent determinant expansion. Orient each factor, assigning its
        # two letters to the derivative and singleton respectively.
        expected=Counter()
        for mask in range(16):
            left=[t[(mask>>j)&1] for j,t in enumerate(w)]
            right=[t[1-((mask>>j)&1)] for j,t in enumerate(w)]
            if len(set(left))<4 or len(set(right))<4: continue
            J,I=tuple(sorted(left)),tuple(sorted(right))
            expected[J,I]+=(-1)**mask.bit_count()*crossing(left)*crossing(right)
        actual=hit((basis,)+w)
        for key in set(actual)|set(expected):
            J,I=key
            factor=factorial(q-1)//6
            assert actual[key]==factor*expected[key],(q,w,key)
            if actual[key]: nz+=1
    print("q",q,"degree-four inputs",len(words),"nonzero minors",nz)


if __name__=="__main__":
    for q in (5,6,7,8,11): test(q)
