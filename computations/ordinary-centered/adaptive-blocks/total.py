"""Checks of the total tree cutoff and the numerical constants in Section 10."""
from itertools import product
from math import comb, log, log2

assert __debug__


def cat(n):
    return comb(2*n,n)//(n+1)


def trees(W,M):
    # All ordered trees before the extra per-vertex limit.
    return sum(cat(v-1)*comb(W,v)*comb(M,v) for v in range(1,min(W,M)+1))


def check(W,H,M,scale):
    Z = W+1
    ell = (2*Z-1).bit_length()
    y = M*H
    x = 4096*Z**2*ell*scale
    q = y*x
    P = 128*Z*H
    Q = 1024*P
    n = q//(32*P)
    R = q//(16*Z)
    assert n >= 4*M and R > 3*M*P
    assert M*P+W*M*H < R
    assert Z*(12*R+2)+R+y < q
    assert 3*M*Q+2*q < n*Q
    assert 20*Z*(R-2*y) >= q
    # Use q as the upper bound for the number a+2 of copies.
    bits = log2(Z*q*W*M)+M*log2(4*W+1)+M*log2(H+1)
    assert bits < log2(x)+y*(5+2*log2(Z))
    estimate = bits+2*y*log2(6*x)+y*(101+7*log2(Z))
    assert estimate <= y*(130+12*log2(Z)+3*log2(x))
    assert 2*log(2)*(130+12*log2(Z)+3*log2(x)) < .9*x/(20*Z**2)


t = 0
for W,M in product(range(1,65), range(2,65)):
    assert 4*trees(W,M) <= (4*W+1)**M-1
    t += 1
print("tree counts", t)

t = small = 0
for W,H,J,z in product((1,2,3,7,81,256,3000,2**48), (1,2,5,11,2**13),
                       (2,3,8,127,2**16), (1,2,2**20)):
    for M in (J,J+W-1):
        check(W,H,M,z)
        t += 1
        small += (W > M)
print("parameter choices", t, "with W > M", small)

print("example family, s=2 and J=2, M0=2")
print("m q old-OB-cost variable-cost total-count-cost")
for m in [1,10,100,10**3,10**6]:
    s = 2
    W = m+1
    J = s
    scale = (W+1)**2*(2*W+1).bit_length()
    old = 4096*scale*W*J*(s-1)
    adaptive = 2**18*scale*(J+2*(s-1)+2*W+1)
    new = 4096*scale*J*(s-1)
    q = new
    a = q-s
    assert new*W == old
    assert a-m-4 >= 0
    for g in (1,2,a):
        first = (m+g+1)*a+s
        assert first+q+(a-m-4)*a+2*(a-s)==a*(a+g)
        assert first-q == (m+g)*a
        assert q+J*a < (J+1)*(a+1)
    print(m,q,old,adaptive,new)
