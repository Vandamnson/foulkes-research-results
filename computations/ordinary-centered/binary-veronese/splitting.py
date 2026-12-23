"""Divisor Koszul Euler character versus repeated specialization of a linear root."""
import sys
from pathlib import Path
from itertools import product as words
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-diagonal"))
from diagonal import product, divisor, clean, add, line
assert __debug__


def via_divisor(n,j,i,u,k,P):
    s = n+j
    D = s+u+k
    ans = ()
    for l in range(i+1):
        val = product(line(1,n*(D-l)-P),line(j,D-l+1-j),divisor(s,i,u,k,l))
        ans = add(ans,val,(-1)**(i-l))
    return clean(ans)


def via_roots(n,j,i,u,k,P):
    s = n+j
    D = s+u+k
    total = ()
    surviving = killed = negative = 0
    for word in words("HL",repeat=n):
        r = word.count("L")
        t = i-r
        if not 0<=t<=j:
            continue
        a,b = D,s-i
        e = -P
        level = i
        # A kernel restriction has cost equal to the current L degree
        # of the form at x and one unit of its coefficient degree.
        for letter in word:
            if letter=="L":
                e += b
                level -= 1
            else:
                e += a-level
                b -= 1
        pairs = sum(word[h+1:].count("L") for h,l in enumerate(word) if l=="H")
        assert b+1-j==1-t
        assert e==(n-r)*(D-t)+r*(s-i)-P-2*pairs
        assert n*(s-i)-P<=e
        val = product(line(1,e),line(j-t,a+1-j),line(t,b+1-j))
        if t>=2:
            assert not val
            killed += 1
        if val:
            surviving += 1
            negative += e<=-2
        total = add(total,val)
    return clean(total),surviving,killed,negative


def main():
    count = surviving = killed = negative = zero = 0
    for s in range(1,9):
        for j in range(s+1):
            n = s-j
            for k in sorted({1,s//2+1,s,s+2}):
                for u in sorted({0,k-1}):
                    for i in range(min(s,k)+1):
                        for P in sorted({-2,0,n,2*n,n*s}):
                            x = via_divisor(n,j,i,u,k,P)
                            y,m,l,r = via_roots(n,j,i,u,k,P)
                            assert x==y,(s,j,i,u,k,P)
                            count += 1
                            surviving += m
                            killed += l
                            negative += r
                            zero += not x
    assert min(negative,killed,surviving)>0
    print("Euler comparisons",count,"zero",zero)
    print("nonzero word terms",surviving,"with negative line cohomology",negative)
    print("acyclic terms with at least two residual L roots",killed)


if __name__=="__main__":
    main()
