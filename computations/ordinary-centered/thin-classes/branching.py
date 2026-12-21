"""Exact one-step laws, point masses under a width tilt, and joint contents."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, prod


@cache
def dim(a):
    return prod(Q(a[i]-a[j]+j-i,j-i) for j in range(len(a)) for i in range(j))


def spread(a):
    n = len(a)
    return 3+Q(a[0]-a[-1], n)


def variance(a):
    n = len(a)
    return (sum(x*x for x in a)-Q(sum(a)**2,n)+sum(
        (n-1-2*i)*x for i,x in enumerate(a)))/(n*n-1)


def children(a):
    return product(*(range(y,x+1) for x,y in zip(a,a[1:])))


def shapes(n, cap):
    if not n:
        yield ()
        return
    for i in range(cap+1):
        for b in shapes(n-1,i):
            yield (i,)+b


@cache
def laws(a):
    if len(a)==1:
        return Counter({a:1})
    ans=Counter()
    for b in children(a):
        k=sum(a)-sum(b)
        for rest,num in laws(b).items():
            ans[(k,)+rest]+=num
    return ans


def one_step():
    width = atoms = windows = cases = 0
    maximum = Q(0)
    for n in range(4,9):
        trial=[a for a in shapes(n-1,4)]
        trial=[a+(0,) for a in trial]
        for pos in range(1,n):
            trial.extend([(25*n,)*pos+(1,)*(n-pos-1)+(0,),
                          (26*n,)+(24*n,)*(pos-1)+(3,)*(n-pos)])
        for a in trial:
            cs=list(children(a))
            assert sum(map(dim,cs)) == dim(a)
            assert sum(dim(b)*variance(b) for b in cs)==dim(a)*variance(a)
            cases+=1
            i=max(range(n-1),key=lambda i:a[i]-a[i+1])
            gap=a[i]-a[i+1]
            for t in sorted(set((0,1,n-3))):
                mass={b:dim(b)/spread(b)**t for b in cs}
                ratio=sum(mass.values())*spread(a)**t/dim(a)
                maximum=max(maximum,ratio)
                # Lemma 4 and max(x/x',y/y'). W'/W loses at most the unit shift.
                assert ratio<=2*Q(n-2,n-2-t)*(1+Q(1,3*(n-1)))**t
                width+=1
                slices=Counter()
                for b,c in mass.items():
                    slices[b[:i]+b[i+1:]]+=c
                for b,c in mass.items():
                    fixed=b[:i]+b[i+1:]
                    assert c*(gap+1)<=16*n*slices[fixed]
                    atoms+=1
                    if gap>=8*n:
                        direction = 1 if 2*b[i]<=a[i]+a[i+1] else -1
                        other=b[:i]+(b[i]+direction*(gap//(8*n)),)+b[i+1:]
                        assert 2*mass[other]>=c
                        windows+=1
    print("Interlacing sums and variance martingales",cases)
    print("Tilted width moments",width,"largest ratio %.6f"%maximum)
    print("Conditional point checks",atoms,"with nonzero comparison distance",windows)


def joint():
    count=pairs=0
    for n in range(2,7):
        for top in shapes(n-1,3):
            a=top+(0,)
            w=laws(a)
            assert sum(w.values())==dim(a)
            assert all(w[tuple(sorted(k))]==num for k,num in w.items())
            for m in range(1,n+1):
                prefixes=Counter()
                for k,num in w.items():
                    prefixes[k[:m]]+=num
                # Direct uniform weak compositions for the one-row case.
                if not any(a[1:]):
                    for k,num in prefixes.items():
                        r=a[0]-sum(k)
                        assert num==(comb(r+n-m-1,n-m-1) if m<n else int(not r))
                        pairs+=1
                count+=len(prefixes)
    print("Joint content counts",count,"one-row comparisons",pairs)
    # For a row of size nH, the all-zero specified event has a closed product.
    for n in (10,30,100,300,1000):
        h=n
        m=n//2
        p=Q(comb(n*h+n-m-1,n-m-1),comb(n*h+n-1,n-1))
        assert p==prod(Q(n-1-i,n*h+n-1-i) for i in range(m))
        assert (1+variance((n*h,)+(0,)*(n-1))) < (h+1)**2
        assert p*(h+1)**m<=1
    print("Exact one-row joint events through rank 1000")


if __name__=="__main__":
    one_step()
    joint()
