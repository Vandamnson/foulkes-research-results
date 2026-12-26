"""Compute the common kernel on highest weight spaces in small symmetric powers."""
from itertools import combinations,combinations_with_replacement,product
from collections import Counter,defaultdict
from pathlib import Path
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def raising(word,q):
    col = Counter()
    for j,S in enumerate(word):
        for i in S:
            if i and i-1 not in S:
                T = tuple(u-int(u==i) for u in S)
                col["E",i,tuple(sorted(word[:j]+word[j+1:]+(T,)))]+=1
    return col


def sign(L):
    return (-1)**sum(x>y for x,y in combinations(L,2))


def apply(word,m):
    col = Counter()
    s = m+2
    for indices in combinations(range(len(word)),s):
        rem = tuple(w for j,w in enumerate(word) if j not in indices)
        blocks = [word[i] for i in indices]
        # Assign one slot of each factor to the alternating row list and the
        # other positions to the ordered columns of the derivative matrix.
        for choices in product(range(m),repeat=s):
            I = tuple(w[j] for w,j in zip(blocks,choices))
            if len(set(I))<s: continue
            J = tuple(w[:j]+w[j+1:] for w,j in zip(blocks,choices))
            if len(set(J))<s: continue
            col["D",tuple(sorted(I)),tuple(sorted(J)),rem]+=(
                (-1)**sum(choices)*sign(I)*sign(J))
    return col


def test(m,q,l):
    A = list(combinations(range(q),m))
    by_weight = defaultdict(list)
    for word in combinations_with_replacement(A,l):
        wt = tuple(sum(i in S for S in word) for i in range(q))
        if wt==tuple(sorted(wt,reverse=True)): by_weight[wt].append(word)
    high = kernel = outside = 0
    for wt,words in sorted(by_weight.items()):
        columns = [raising(w,q) for w in words]
        old = len(words)-rank(columns)
        if old==0: continue
        high += old
        violates = wt[m-1]<l-m or sum(wt[m+1:])>m*m-1
        outside += violates*old
        for col,w in zip(columns,words): col.update(apply(w,m))
        d = len(words)-rank(columns)
        kernel += d
        if violates: assert not d,(m,q,l,wt)
    print(m,q,l,comb(len(A)+l-1,l),high,kernel,outside)
    assert kernel and high>=kernel
    return outside


if __name__ == "__main__":
    print("m q l dimension highest kernel highest-outside-bound")
    total = sum(test(2,q,l) for q in (4,5,6) for l in (4,5,6))
    total += sum(test(3,q,l) for q in (5,6) for l in (5,6))
    assert total
