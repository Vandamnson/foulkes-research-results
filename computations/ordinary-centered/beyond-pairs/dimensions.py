"""Check the difference in exponents and the elementary central-binomial estimate."""
from math import comb

for k in range(1, 2001):
    assert 4*k*comb(k, k//2)**2 >= 4**k
    if k < 225:
        continue
    j = 2*((k+2)//4)
    assert 10*comb(k, j) >= 9*comb(k, k//2)
    assert 48*comb(j+6, 3) >= k**3
    D = comb(k, j)*comb(j+6, 3)
    V = 2**(k-4)*(k*k+15*k+48)
    if k <= 260 or k % 200 == 0:
        assert sum(comb(k, p)*comb(p+4, 2) for p in range(0, k+1, 2)) == V
    assert D > 2*V and D-k*k-15 > V+5
    if k in (225, 241, 500, 1000, 2000):
        print("k j floor of 1000 D/V", k, j, 1000*D//V)
        if k == 241:
            print("source exponent", V)
            print("target exponent", D-k*k-15)
# Prove the comparison at the lower endpoint by the uniform elementary bound.
k = 225
assert 9*15*k*k > 120*(k*k+15*k+48)
print("central estimate checked through k=2000")
