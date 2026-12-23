"""Compute both ordinary multiplicities from the first row and check the bound."""
from terms import M, lower, add, Counter
from increments import degree
from itertools import product
from math import comb
assert __debug__


def ordinary(n,c,tail):
    assert n*c>=sum(tail)+tail[0]
    assert sum(tail[:2])<2*(c+1)
    out = degree(n,tail)
    # Two removed parts of size at least c+1 cannot fit in the first two rows.
    # With just one removal the rest is the unrestricted centered character.
    if tail[0]>c:
        for eta in product(*(range(y,x+1) for x,y in zip(tail,tail[1:]+(0,)))):
            if sum(tail)-sum(eta)>c:
                out -= degree(n-1,tuple(x for x in eta if x))
    assert out>=0
    return out


def incr(L,b,rho):
    return Counter({m:degree(m,rho)-degree(m-1,rho) for m in range(L,b+1)})


def test(L,a,b,q,v,values):
    nu = (q,)*v+(q-2,)*(L-2-v)
    h = q-2
    r = v+1
    d = h-v
    rho = (q-1,)*v
    rest = nu[v:]
    first = incr(L,b,rho+(h,)+rest)
    second = incr(L,b,rho+(h+1,)+rest)
    assert min(first.values())>=0 and min(second.values())>=0
    estimate = Counter()
    separate = Counter()
    for m in range(L,b-r+1):
        add(separate,M(a,b,m,r),d,first[m])
        add(separate,M(a,b,m,r),d+1,second[m])
    for m in range(L,b-r+1):
        paired = min(first[m],second[m+1])
        if paired:
            add(estimate,lower(a,b,m,r),d,paired)
            first[m] -= paired
            second[m+1] -= paired
    for m in range(L,b-r+1):
        add(estimate,M(a,b,m,r),d,first[m])
        add(estimate,M(a,b,m,r),d+1,second[m])
    n = 0
    for B in values:
        assert B>=q and 2*B<=L*(L-2*q)
        assert r==2 or B<=2*a+h+comb(v,2)
        S,T = ordinary(a,b,(B,)+nu),ordinary(b,a,(B,)+nu)
        assert 0<=estimate[B]<=T-S,(a,b,L,q,v,B,S,T,estimate[B])
        print(L,a,b,q,v,B,S,T,T-S,estimate[B],separate[B],flush=True)
        n += 1
    return n


def main():
    print("L a b q v B S T difference paired_bound separate_sum")
    n = 0
    n += test(15,16,17,6,1,[6,7,8,12,16,17,18])
    n += test(15,17,18,6,1,[6,9,17,18,19])
    n += test(15,16,18,6,1,[8,16,17,18])
    n += test(15,17,18,6,2,[7,10,17,18])
    n += test(16,17,18,6,1,[8,17,18])
    n += test(15,18,19,6,1,[6,10,18,19])
    n += test(15,19,20,6,2,[10,15,19,20])
    print("ordinary comparisons",n)


if __name__=="__main__":
    main()
