"""Direct symmetric powers of monomials and a full Weyl alternant."""
from two_sites import actual
from itertools import permutations
from collections import Counter
assert __debug__


def tuples(s,r,bound):
    if r==1:
        if s<=bound:
            yield (s,)
        return
    for x in range(min(bound,s)+1):
        for rest in tuples(s-x,r-1,bound):
            yield (x,)+rest


def direct(n,c,r):
    d = [Counter() for _ in range(n+1)]
    d[0][(0,)*r] = 1
    for mon in tuples(c,r,c):
        for j in range(1,n+1):
            for key,t in d[j-1].items():
                d[j][tuple(x+y for x,y in zip(key,mon))] += t
    return d[n]


def coefficient(d,shape):
    n = len(shape)
    ans = 0
    for p in permutations(range(n)):
        inv = sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        ans += (-1)**inv*d[tuple(x+y-i for i,(x,y) in enumerate(zip(shape,p)))]
    return ans


def main():
    ncases = double = positive = 0
    for r in (3,4):
        for n,c in ((5,3),(6,3),(6,4),(7,3),(8,3),(7,4),(6,5)):
            d = direct(n,c,r)
            for shape in tuples(n*c,r,n*c):
                A,*tail = shape
                if not tail[-1] or any(x<y for x,y in zip(shape,shape[1:])):
                    continue
                if tail[1]>c or sum(tail[:3])>=3*(c+1):
                    continue
                row = actual(n,c,tuple(tail))
                assert coefficient(d,shape)==row[-1],(n,c,shape,row)
                ncases += 1
                double += int(row[2]>0)
                positive += int(row[2]>0 and row[3]>0)
    print("direct monomial comparisons",ncases)
    print("nonzero second corrections",double)
    print("of these also positive ordinary",positive)


if __name__=="__main__":
    main()
