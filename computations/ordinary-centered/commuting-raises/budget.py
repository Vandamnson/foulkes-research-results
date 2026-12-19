"""Integer checks on labels, cost bounds, and the final scalar degrees.
No choice of a random specialization is used.
"""
from itertools import product
from math import comb
assert __debug__


def floor_root(n,k):
    assert n>=0 and k>=1
    l,r = 0,1
    while r**k<=n:
        l,r = r,2*r
    while r-l>1:
        m = (r+l)//2
        if m**k<=n: l=m
        else: r=m
    return l


def slots(p,r):
    i=0
    while True:
        t = p+r+11+i
        total = t+2-p
        for a in range(total+1):
            for b in range(total+1-a):
                yield t,(a,b,total-a-b)
        i+=1


def labeling():
    cases = 0
    for p,r in product(range(5),repeat=2):
        if not p+r: continue
        seen = set()
        it = slots(p,r)
        for j in range(101):
            for _ in range(j+2):
                t,a = next(it)
                assert (t,a) not in seen
                seen.add((t,a))
                assert sum(a)+p==t+2 and t>=r
                weight = t+2*r+sum(i*k for i,k in zip(a,(3,5,7)))
                assert t-p-r-11<=floor_root(27*(j+1)**2,3)
                extra = max(weight-112*(p+r),0)
                assert extra**3<=24**3*(j+1)**2
                cases += 1
    print("Distinct labels and integer cost checks",cases)


def seeds():
    count = 0
    for m in range(120):
        a,b = divmod(m,3)
        for rem in range(100,400):
            parity = (rem-a-3*b)%2
            n = rem-a-3*b-15*parity
            i = (3*(n//2))%5
            j = (n-4*i)//10
            assert j>=0 and a+3*b+15*parity+4*i+10*j==rem
            assert 3*a+b==m
            assert 5*(9*b+45*parity+12*i+6*j)<=3*rem+5*111
            count += 1
    print("Filler decompositions",count)


def large():
    for v in [10**48,10**48+1,10**55+3,10**72+1]:
        u = v//10**8
        # The upper bound on all color degrees, rounded up.
        bound = 112*u+24*(floor_root((v+u)**2*u,3)+1)
        n = floor_root(v,4)//5
        # t = 11,...,n gives binom(t+4,2) scalar labels.
        number = comb(n+5,3)-comb(15,3)
        cost = 10*n**4
        assert (number*1000)**4>=v**3
        assert (cost+bound)*10<=v
        assert 5*(v-6-2*u)>15*(cost+bound)+3*v+5*111
        print("v",v,"color and free degree below one tenth, scalar labels",number)


if __name__=="__main__":
    labeling()
    seeds()
    large()
