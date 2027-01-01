"""Integer bounds, reflection pairs and recovery of sample matching edges."""
from collections import Counter
from math import comb,isqrt
from random import Random


def bounds(K):
    s = isqrt(K)
    b = s//51
    assert s>=512 and b>=10
    A = (354*s+99)//100
    B = 46*s//100
    r = B+1
    a = (3*s+1)//2
    assert a*(a+1)//2>K
    assert 2*s*r+r*(r-1)//2>K
    assert 100*(K//(6*s))<=17*s
    assert 9*K//10+2+b<=K
    assert K-1-9*K//10-423*s*b//100-5*s//2>=6*s
    assert 5*(5*s//2-3*s//2-17*s//100-1)>=4*s
    assert 177**b>4*23**b*(51*(b+1))**3>4*23**b*K*s
    lhs = 40*s*comb(A,b)
    rhs = 153*K*s*s*comb(B,b)
    assert lhs>rhs and 4*(9*K//10+1)+K+1<=6*K
    return lhs//rhs


def weight(c):
    return sum(k*v for k,v in c.items())


def sample(K,data,mark,rng):
    s = isqrt(K)
    b = s//51
    A = (354*s+99)//100
    start = weight(data)
    assert start<=9*K//10
    out = data.copy()
    x = mark or 0
    assert x==0 or out[x]
    if x:
        out[x] -= 1
    choices = [a for a in range(2*s,6*s) if not data[a]]
    selected = sorted(rng.sample(choices,A))
    positions = rng.sample(range(A),b)
    first = [selected[i] for i in positions]
    second = [selected[-1-i] for i in positions]
    assert 100*(sum(first)+sum(second))<=846*s*b
    chosen = min((first,second),key=sum)
    out.update(chosen)
    gap = K-1-weight(out)-x
    assert gap-5*s//2>=6*s
    options = [h for h in range(1,5*s//2+1)
               if not out[x+h] and not out[gap-h] and x+h!=gap-h]
    assert 5*len(options)>=4*s
    h = rng.choice(options)
    raised,T = x+h,gap-h
    out.update([raised,T])
    assert weight(out)==K-1 and sum(out.values())<=K
    # Use just the incoming record plus the multiset of output values.
    for p in (T,raised,*chosen):
        assert out[p]==1
        del out[p]
    old = start-weight(out)
    assert old==x and raised-old==h
    if old:
        out[old] += 1
    assert out==data


if __name__=='__main__':
    assert __debug__
    ratios = [bounds(K) for s in range(512,4097) for K in (s*s,s*s+2*s)]
    print("square interval endpoints and minimum ratio floor",len(ratios),min(ratios))
    count = 0
    rng = Random(165)
    for s in (512,560,561,768,1024,2048):
        for K in (s*s,s*s+2*s):
            j = 9*K//10
            hist = Counter()
            t = 2*s
            while weight(hist)+t<=j:
                hist[t] += 1
                t += 1
            hist[1] += j-weight(hist)
            for data in (Counter(),Counter({1:j}),Counter({j:1}),hist,
                         Counter(range(1,s+1)),Counter({6*s:j//(6*s)})):
                for mark in [None,0]+sorted(data)[:3]:
                    sample(K,data,mark,rng)
                    count += 1
    print("recovered edges",count)
