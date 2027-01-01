"""Round-trip the reserve encodings. Multiplicities are stored sparsely."""
from collections import Counter
from math import comb
from random import Random


def digits(out,index,places,base):
    for p in places:
        index,d = divmod(index,base)
        if d:
            assert not out[p]
            out[p] = d
    assert not index


def read_digits(out,places,base):
    return sum(out.pop(p,0)*base**i for i,p in enumerate(places))


def weight(out):
    return sum(t*n for t,n in out.items())


def middle(K,X,a,b,index):
    reserved = range(128,138)
    def phi(x):
        return x+(0 if x<40 else 2 if x<126 else 12)
    out = Counter()
    for side,data in enumerate((a,b)):
        for t,n in data.items():
            out[phi(2*t+side)] += n
    assert 5*weight(out)<=16*(weight(a)+weight(b))
    base = 1+K//50000
    digits(out,index,reserved,base)
    z = X+1-weight(out)
    assert z>=1600
    out[41] = z%40
    out[40] = (z-41*out[41])//40
    assert weight(out)==X+1 and min(out.values())>=0
    del out[40],out[41]
    assert read_digits(out,reserved,base)==index
    result = (Counter(),Counter())
    for t,n in out.items():
        val = t-(0 if t<40 else 2 if t<128 else 12)
        assert phi(val)==t
        result[val%2][val//2] += n
    assert result==(a,b)


def large(K,c,X,Y,a,b,index):
    high = [t for t,n in a.items() if t>=c-1 for _ in range(n)]
    assert len(high)<=1
    tag = high[0]-c+2 if high else 0
    first = Counter({t+1:n for t,n in a.items() if t<c-1})
    assert all(2<=p<c for p in first)
    second = Counter({2*t:n for t,n in b.items()})
    base = 1+K//2000
    reserved = range(7,18,2)
    digits(second,tag*(Y+2)+index,reserved,base)
    z = X+1-weight(first)-weight(second)
    assert z>=8
    second[5] = (2*z)%3
    second[3] = (z-5*second[5])//3
    assert min(second.values())>=0 and weight(first)+weight(second)==X+1
    read,check = divmod(read_digits(second,reserved,base),Y+2)
    assert index==check
    aa = Counter({t-1:n for t,n in first.items()})
    if read:
        aa[c-2+read] += 1
    assert aa==a and Counter({t//2:n for t,n in second.items() if not t%2})==b


def small(K,c,X,Y,a,b):
    out = Counter()
    for side,data in enumerate((a,b)):
        for t,n in data.items():
            out[2*t+2+side] += n
    m0 = 2*Y+3
    T = X-2*m0-1-weight(out)
    assert T>=K//10-26 and 5000*(T-12)*T>=48*K*K and K*K>=5000*30*K
    for t in {T%2,T//6-(T//6-T)%2}:
        for j in {0,(T-3*t)//2}:
            s = (T-3*t)//2-j
            m = m0+j
            lam,gamma = out.copy(),Counter()
            lam.update({2:s,3:t})
            (lam if c==0 else gamma)[m+1] = 1
            assert m+weight(lam)+weight(gamma)==X
            assert max(lam if c==0 else gamma)==m+1
            assert (gamma if c else lam).pop(m+1)==1
            assert (lam.pop(2),lam.pop(3))==(s,t)
            res = (Counter(),Counter())
            for p,n in lam.items():
                res[p%2][(p-2)//2] += n
            assert res==(a,b)


def examples(Y):
    rng = Random(Y)
    for p in (1,2,19,20,21,62,63,64,Y):
        if p<=Y:
            yield Counter({p:Y//p}),Counter()
            yield Counter(),Counter({p:Y//p})
    for _ in range(5):
        data = (Counter(),Counter())
        r = Y
        while r:
            t = rng.randint(1,r)
            data[rng.randrange(2)][t] += 1
            r -= t
        yield data


if __name__=='__main__':
    assert __debug__
    for e in range(1,4):
        for c in range(e+1):
            shift = int(c>=2)
            assert sum(comb(m+shift+c,c) for m in range(4-e))<=9
    print("omitted supports 1 to 3")
    tests = [0,0,0]
    for K in (2**18,2**18+1,300000,10**6):
        assert K**10>30*K*50000**10 and K**6>K**2*2000**6
        for D in (2,5,K//10):
            Y = 2*D+4
            X = K-3*D-8
            assert 30*K>=3*(2*Y+2+9*(K+1))
            for a,b in examples(Y):
                for i in (0,1,30*K-1):
                    middle(K,X,a,b,i)
                    tests[0] += 1
            Y = D+2
            for a,b in examples(Y):
                for c in (0,1):
                    small(K,c,K-c,Y,a,b)
                    tests[1] += 1
            for c in (D+5,K//4):
                Y = D+c
                X = K-c
                for a,b in examples(Y):
                    for i in (0,1,Y+1):
                        large(K,c,X,Y,a,b,i)
                        tests[2] += 1
    print("middle small large",*tests)
