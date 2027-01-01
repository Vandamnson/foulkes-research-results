"""Labelled one-receiver checks for Marked.md, using Python 3.10+."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product, combinations, combinations_with_replacement
from math import comb, prod
from labelled_check import PRIME, rank


@lru_cache(None)
def picks(s, r):
    # Export r letters to w, dropping a common factorial.
    data = Counter()
    for choice in combinations(range(len(s)),r):
        data[(tuple(s[j] for j in choice),
              tuple(v for j,v in enumerate(s) if j not in choice))] += 1
    return tuple(data.items())


def marked(ss):
    m, b = len(ss), len(ss[0])
    coefficients = Counter()
    for choice in product(*(picks(s,b-m+2 if i==0 else 1)
                            for i,s in enumerate(ss))):
        exported, residual = zip(*(x[0] for x in choice))
        coefficients[(tuple(sorted(sum(exported,()))),residual)] += prod(
            x[1] for x in choice)
    return {key: v % PRIME for key,v in coefficients.items() if v % PRIME}


def direct(m,b,n):
    # Test even the types of greater second part in these small examples.
    # When n=m the balanced weight contains one determinant power.
    alphabet = list(combinations_with_replacement(range(n),b))
    grouped = defaultdict(list)
    for ss in product(alphabet,repeat=m):
        letters = sum(ss,())
        wt = tuple(letters.count(j) for j in range(n))
        if tuple(sorted(wt,reverse=True)) == wt:
            grouped[wt].append(ss)
    defect = 0
    for wt,group in grouped.items():
        lost = len(group)-rank(map(marked,group))
        assert lost == int(wt==(b,)*m), (m,b,n,wt,lost)
        defect += lost
    print("m,b,n =",m,b,n,"dominant weights",len(grouped),
          "inputs",sum(map(len,grouped.values())),"kernel",defect)


@lru_cache(None)
def terms(m,h):
    # p_0,...,p_{m-2} form a basis. Expand p_{m-1} as minus their sum.
    out = []
    for k in combinations(range(m),h):
        data = {}
        if m-1 in k:
            for i in range(m-1):
                if i not in k:
                    v = k[:-1]+(i,)
                    data[tuple(sorted(v))] = (-1)**(1+sum(j>i for j in k[:-1]))
        else:
            data[k] = 1
        out.append((sum(1<<i for i in range(m) if i not in k),tuple(data.items())))
    return out


def wedge_tests(m,hs):
    b = len(hs)
    for factors in product(*(terms(m,h) for h in hs)):
        cover, count = 0, 0
        for mask,_ in factors:
            cover |= mask
            count += mask & 1
        if cover != (1<<m)-1 or count < b-m+2:
            continue
        yield {tuple(k for k,c in term):prod(c for k,c in term) % PRIME
               for term in product(*(col for mask,col in factors))}


def exterior(m,b):
    checked, total, largest = 0, 0, 0
    for hs in combinations_with_replacement(range(m),b):
        if hs == (m-1,)*b:
            continue
        # Avoid unnecessarily large Cartesian products in this finite check.
        if prod(comb(m,h) for h in hs) > 25000:
            continue
        dim = prod(comb(m-1,h) for h in hs)
        r = rank(wedge_tests(m,hs))
        assert r == dim, (m,hs,r,dim)
        checked += 1
        total += dim
        largest = max(largest,dim)
    print("m,b =",m,b,"column lists",checked,"rank sum",total,"max rank",largest)


if __name__ == "__main__":
    for case in [(2,2,2),(2,5,2),(3,3,3),(3,4,3),(3,5,3),(4,4,2),(4,5,2),(5,5,2)]:
        direct(*case)
    for m in range(2,6):
        for b in range(m,m+3):
            exterior(m,b)
