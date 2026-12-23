"""Compare the alternating numerator with the rank of actual relation matrices."""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import gcd
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'binary-pairs'))
from terms import G
assert __debug__


def rank(columns):
    # Fraction-free elimination over the rationals.
    rows = {}
    for col in columns:
        d = Counter(col)
        while d:
            p = min(d)
            if p not in rows:
                rows[p] = d
                break
            b = rows[p]
            u,v = b[p],d[p]
            z = gcd(u,v)
            u,v = u//z,v//z
            d = Counter({i:u*d[i]-v*b[i] for i in d.keys()|b.keys() if u*d[i]!=v*b[i]})
    return len(rows)


def compositions(n,r):
    if n<0:
        return
    if r==1:
        yield (n,)
        return
    for i in range(n+1):
        for tail in compositions(n-i,r-1):
            yield (i,)+tail


def matrix(exp,v,n):
    # Invariant coordinates u_i = sum_j binom(i,j)(-X)^(i-j) z_j,
    # i>=1, modulo z_0. Resolve the sequence u_i^exp[i-1].
    # The shifted Koszul differential from degree -1 uses v+1 marked indices.
    r = len(exp)
    mats = defaultdict(list)
    for D in combinations(range(r),v+1):
        for alpha in compositions(n-sum(exp[i] for i in D),r):
            weight = (sum((i+1)*j for i,j in enumerate(alpha))+
                      sum((i+1)*exp[i] for i in D))
            col = {}
            for s,i in enumerate(D):
                beta = list(alpha)
                beta[i] += exp[i]
                col[D[:s]+D[s+1:],tuple(beta)] = (-1)**s
            mats[weight].append(col)
    return Counter({w:rank(cols) for w,cols in mats.items()})


def hilbert(exp,v,n):
    # P_n computed with the Gaussian for all variables, including z_0.
    coeff = Counter()
    pos = neg = 0
    for t in range(v+1,len(exp)+1):
        for D in combinations(range(len(exp)),t):
            shift = sum((i+1)*exp[i] for i in D)
            m = sum(exp[i] for i in D)
            if m>n:
                continue
            sign = (-1)**(t-v-1)
            for i,x in enumerate(G(len(exp),n-m)):
                coeff[i+shift] += sign*x
                if sign<0:
                    neg += x
                else:
                    pos += x
    assert all(z>=0 for z in coeff.values())
    return coeff,pos,neg


def main():
    tests = negatives = comparisons = 0
    for r in range(2,6):
        models = {(1,)*r,(2,)*r,tuple(1+i%3 for i in range(r))}
        for e in sorted(models):
            for v in range(1,r):
                old = Counter()
                for n in range(9):
                    actual = matrix(e,v,n)
                    p,pos,neg = hilbert(e,v,n)
                    other = Counter(p)
                    other.subtract(old)
                    keys = set(actual)|set(other)
                    assert all(actual[w]==other[w] for w in keys)
                    tests += 1
                    comparisons += len(keys)
                    negatives += bool(neg)
                    if e==(1,1,1,1) and v==1 and n==3:
                        assert actual[6]==3
                        print("example at relative site count 3 and weight 6")
                        print("relation matrix rank",actual[6],"signed increment",other[6])
                    if e==(1,2,3,1) and v==1 and n==7:
                        print("mixed powers",e,"site count",n,"translation invariant rank",
                              sum(actual.values()),"total positive and negative terms",pos,neg)
                    old = p
    print("resolution strands",tests,"with negative terms",negatives)
    print("matrix and Hilbert coefficient comparisons",comparisons)


if __name__=="__main__":
    main()
