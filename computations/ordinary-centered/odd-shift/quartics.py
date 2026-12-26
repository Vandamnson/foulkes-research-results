"""Central and near-central multiplicities on the Gram and top sectors."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb


def symmetric(weights,n):
    a=[Counter({0:1})]+[Counter() for _ in range(n)]
    for w in weights:
        for i in range(1,n+1):
            for deg,value in a[i-1].items():
                a[i][deg+w]+=value
    for i in range(n+1):
        assert sum(a[i].values())==comb(i+len(weights)-1,i)
    return a


def mult(a,b,m):
    # Exponents measured relative to the middle, in steps of one.
    return sum(c*(b[m-i]-b[m+1-i]) for i,c in a.items())


if __name__=="__main__":
    p=[i+j for i,j in combinations_with_replacement((-1,0,1),2)]
    c=[-2,-1,0,1,2]
    assert sorted(p)==sorted(c+[0])
    n=64
    gram=symmetric(p,n)
    top=symmetric(c,n)
    quad=symmetric([-1,0,1],n)
    for i in range(n+1):
        assert quad[i][i%2]-quad[i][i%2+1]==1
        assert gram[i]==sum(top[:i+1],Counter())
        for j in range(i,min(i+1,n)+1):
            terms=[mult(gram[i],top[j],m) for m in range(2*i+2*j+1)]
            assert min(terms)>=0
            assert sum((2*h+1)*v for h,v in enumerate(terms))==sum(gram[i].values())*sum(top[j].values())
            if i in (2,4,8,16,32,64) and i==j:
                print("equal counts",i,"first three multiplicities",*terms[:3])
