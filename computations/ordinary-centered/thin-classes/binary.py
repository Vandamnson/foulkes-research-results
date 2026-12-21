"""Exact central binary multiplicities and the normalization in (30)."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, exp, log, pi
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"absolute-rows"))
from coefficients import full, top


def rectangle(a,d):
    assert a*d%2==0
    m=a*d//2
    row=[1]+[0]*m
    for i in range(1,a+1):
        # Expand (1-q^(d+i))/(1-q^i) at the origin up to the middle.
        for j in range(m,d+i-1,-1):
            row[j]-=row[j-d-i]
        for j in range(i,m+1):
            row[j]+=row[j-i]
    return row[m]-row[m-1]


def check():
    direct=prodtest=positive=0
    for a in range(2,10):
        for d in range(2,12,2):
            m=a*d//2
            by_weight=Counter(map(sum,combinations_with_replacement(range(a+1),d)))
            assert by_weight[m+1]==by_weight[m-1]
            assert by_weight[m]-by_weight[m-1]==rectangle(a,d)
            direct+=1
    for a in range(2,7):
        for d in range(2,29//a,2):
            binary=rectangle(a,d)
            assert binary==full(d,a)[(a*d//2,)*2]
            for l in range(1,29//a-d+1):
                result=full(d+l,a)
                for w,f in full(l,a).items():
                    if not f or not binary:
                        continue
                    t=result[top(w,a*d//2,2)]
                    assert t*comb(l+a+1,a+1)>=f*binary
                    assert t>=max(f,binary)
                    prodtest+=1
                    positive+=binary>1
    print("Direct binary counts, products, products with more than one binary vector",
          direct,prodtest,positive)


def limits():
    predicted=12**1.5/(4*pi)
    print("a d log(multiplicity)/a-log(d/a) normalized integral / predicted constant")
    for a in (8,12,18,24,32,48,64,80):
        d=a*a
        c=rectangle(a,d)
        u=d/(a+1)
        logp=log(c)-(a+1)*log(1+u)-d*log(1+1/u)
        ratio=exp(logp)*a**5*(u*(1+u))**2/predicted
        print(a,d,"%.6f %.6f"%(log(c)/a-log(d/a),ratio))
        assert c>0 and 0.05<ratio<3
    assert abs(ratio-1)<0.1


if __name__=="__main__":
    check()
    limits()
