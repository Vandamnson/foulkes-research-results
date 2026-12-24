"""Scalar insertion with more boxes than available scalar powers."""
from collections import Counter
from math import prod, factorial
from fractions import Fraction as Q
from functools import cache
assert __debug__


def diagrams(n,bound):
    if not n:
        yield ()
    for i in range(min(n,bound),0,-1):
        for tail in diagrams(n-i,i):
            yield (i,)+tail


def predecessors(shape):
    for j,v in enumerate(shape):
        if j+1<len(shape) and shape[j+1]==v:
            continue
        yield tuple(y for y in shape[:j]+(v-1,)+shape[j+1:] if y)


@cache
def spectrum(w,d):
    # Transpose, then use principal specialization of Weyl's product.
    h=tuple(sum(v>j for v in w) for j in range(d))
    e=sum(i*v for i,v in enumerate(h))
    f=[0]*e+[1]
    for i in range(d):
        for j in range(i+1,d):
            if h[i]!=h[j]:
                k=j-i+h[i]-h[j]
                f+=[0]*k
                for l in range(len(f)-1,k-1,-1):
                    f[l]-=f[l-k]
    for i in range(d):
        for j in range(i+1,d):
            if h[i]!=h[j]:
                k=j-i
                for l in range(k,len(f)):
                    f[l]+=f[l-k]
                assert not any(f[-k:])
                f=f[:-k]
    assert min(f)>=0 and f[-1]
    assert sum(f)==prod(Q(h[i]-h[j]+j-i,j-i) for i in range(d) for j in range(i+1,d))
    return tuple(f)


def coupling(s,t,d):
    # Quantile match gives an integer transport of the normalized scalar weights.
    a,b=sum(s),sum(t)
    i=j=u=v=0
    total=0
    while total<a*b:
        while not u:
            u=s[i]*b
            i+=1
        while not v:
            v=t[j]*a
            j+=1
        assert 0<=j-i<d
        h=min(u,v)
        total+=h
        u-=h
        v-=h


def main():
    paths=large=couplings=over=0
    maximum=Q()
    for d in (2,3,4,5,6,8):
        for n in range(1,17):
            for end in diagrams(n,d-1):
                top=spectrum(end,d)
                for start in predecessors(end):
                    coupling(spectrum(start,d),top,d)
                    couplings+=1
                counts=Counter({end:1})
                for b in range(1,n+1):
                    fresh=Counter()
                    for shape,c in counts.items():
                        for start in predecessors(shape):
                            fresh[start]+=c
                    counts=fresh
                    weight=Q(sum(c*sum(spectrum(start,d)) for start,c in counts.items()),sum(top))
                    assert weight<=Q(factorial(n)//factorial(n-b),(d-end[0])**b)
                    paths+=1
                    large+=n>=d
                    over+=weight>1
                    maximum=max(maximum,weight)
    assert over>0
    print("single-box normalized weight transports",couplings)
    print("reverse path sums",paths,"endpoint size at least dimension",large)
    print("sums exceeding one",over,"largest",maximum)


if __name__=="__main__":
    main()
