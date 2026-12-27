"""Exact checks of the coefficient counts in Sections 4 and 5."""
from fractions import Fraction as Q
from math import factorial as fac, comb

assert __debug__

# Series bounds after division by x and x^2 respectively are increasing.
x = Q(1, 16)
assert (1+x)/(1-x)**3 <= 2
assert ((1+x)/(1-x)**3-1)/x <= 6
assert Q(30*4096, 2**17) == Q(15, 16)
for n in [3, 4, 5, 8, 12, 16, 20, 30]:
    L, a = 2*n, 2**17*n**4
    assert max(Q(16*n**3, a), Q(8*n**2, a)) <= x
    assert 3072*n**4+2304*n**3+8*L**2+2*n <= 4096*n**4
    assert (1+Q(1, L))**n < 2
    assert 12+Q(96, 2*3) <= 30
    assert 1+Q(8, L*6) <= 30
    assert (1+Q(1, L))**n*sum(Q(comb(n, q)*2, (q+1)*(q+2)*L**q)
                              for q in range(n+1)) <= 8
    cases = 0
    for e in range(n+1):
        if e:
            assert e+Q(1, 2)+2*(e+Q(1, 2))**2 <= 6*e**2
        for s in range(n//2+1):
            for j in [1, 2]:
                for k in range(j+1):
                    if j-k > e:
                        continue
                    for v in range(e-(j-k)+1):
                        q = s+v
                        if q+2 < e:
                            continue
                        assert q+1 <= L
                        assert fac(q+1) <= fac(q+2-e)*L**max(e-1, 0)
                        for shift in range(j):
                            # Number of site scalar letters from the prefactor
                            # is j-1-shift. Only the second derivative has a choice.
                            low = k+s-(e-j+k-v)-(j-1-shift)
                            assert low == q+1-e+shift
                            merges = max(0, low-2)
                            if merges > q:
                                continue
                            assert 1+v-k-merges+shift <= 2-k+e-s
                            if not (s or k):
                                assert v+shift <= e-1
                            cases += 1
    print('n', n, 'tag counts', cases, 'error ratio at threshold at most', Q(1, 32))
print('recovery times error at most', Q(30*4096, 2**17))
