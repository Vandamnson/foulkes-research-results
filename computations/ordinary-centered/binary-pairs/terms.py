"""Evaluate the marked sums and the possible incidence costs independently."""
import sys
from collections import Counter
from math import comb
from pathlib import Path
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'binary-jets'))
from threshold import subset, G, mul, difference
assert __debug__


def add(d,poly,n=0,c=1):
    if isinstance(poly,dict):
        for i,v in poly.items():
            d[n+i] += c*v
    else:
        for i,v in enumerate(poly):
            d[n+i] += c*v


def M(a,b,m,r,k=1):
    return difference(subset(b-m,a,r,k),subset(a-m,b,r,k))


def unsigned(a,b,m,r):
    d = Counter()
    for n,c,sign in ((b,a,1),(a,b,-1)):
        add(d,mul(G(c-r-1,r),G(c,n-m-r)),2*r+comb(r,2),sign)
    return d


def edge(a,b,m,r,t):
    u,k = a-m-r,b-m-r
    assert u>=0 and 2<=t<=r
    out = Counter()
    shift = t*(a-r)+comb(r+1,2)+r+comb(t,2)
    free = G(r-t,a+b-m-2*r-1)
    add(out,mul(free,G(a-r+t,k-t)),shift)
    add(out,mul(free,G(b-r+t,u-t)),shift+t*(b-a),-1)
    return out


def by_words(a,b,m,r,t):
    u,k = a-m-r,b-m-r
    D = a+b-m-r
    out = Counter()
    for i in range(t,min(t+m,k)+1):
        E = mul(G(m-i+t,i-t),G(r-t,D-r-1))
        off = i*(u+i)+comb(r+1,2)+r+t*(m-i)+comb(t,2)
        add(out,mul(E,G(u+i,k-i)),off)
        add(out,mul(E,G(k+i,u-i)),off+i*(b-a),-1)
    return out


def lower(a,b,m,r):
    # Contribution of one matched pair, with the common shift x^d removed.
    d = Counter(M(a,b,m,r,2))
    add(d,M(a,b,m+2,r-1,2),2)
    if m+r<=a:
        for t in range(2,r+1,2):
            add(d,edge(a,b,m,r,t),0,-1)
    return d


def same(d,e):
    return {x:v for x,v in d.items() if v}=={x:v for x,v in e.items() if v}


def main():
    cases = words = two = small = 0
    for a in range(5,17):
        for b in range(a+1,a+8):
            for r in range(2,min(a-1,6)+1):
                for m in range(max(3,r+1),b-r+1):
                    lhs = Counter(M(a,b,m,r))
                    add(lhs,M(a,b,m+1,r),1)
                    rhs = Counter(M(a,b,m,r,2))
                    add(rhs,M(a,b,m+2,r-1,2),2)
                    add(rhs,unsigned(a,b,m+1,r-1),1)
                    assert same(lhs,rhs)
                    cases += 1
                    if m+r<=a:
                        for t in range(2,r+1):
                            e = edge(a,b,m,r,t)
                            assert same(e,by_words(a,b,m,r,t))
                            assert min(e.values(),default=0)>=0
                            assert all(i>=2*a+comb(r,2)+1 for i,v in e.items() if v)
                            words += 1
                    if r==2 and m+2<=a:
                        u,k = a-m-2,b-m-2
                        val = Counter()
                        add(val,M(a,b,m+2,1,2),2)
                        add(val,edge(a,b,m,2,2),0,-1)
                        expected = Counter()
                        add(expected,M(a-1,b-1,m+1,1,2),2)
                        add(expected,G(a-1,k-1),a+2)
                        add(expected,G(b-1,u-1),b+2,-1)
                        assert same(val,expected)
                        assert min(val.values(),default=0)>=0
                        two += 1
                    estimate = lower(a,b,m,r)
                    for i,x in estimate.items():
                        if r==2 or i<=2*a+comb(r,2):
                            assert x>=0
                            small += 1
        subset.cache_clear()
    print("matched identities",cases)
    print("word sums and support checks",words)
    print("two maximum parts identities",two)
    print("coefficients checked within the proposed theorem",small)


if __name__=="__main__":
    main()
