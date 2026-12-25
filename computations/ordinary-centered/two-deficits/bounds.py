"""Check endpoint arithmetic for the restriction, projector and examples."""
from math import isqrt
from itertools import product

ntests = boundary = zero = maximum = 0
for g, L, E in product((1, 2, 3, 4, 5, 8, 15, 30, 100),
                       (1, 2, 3, 7, 40, 100, 300), (0, 1, 2, 3, 7, 13, 80)):
    d = g+2
    C = 4 if d == 3 else d*(d-1)
    for delta in range(2*(L+E+g+1)+1):
        H = (6*L+3*(g+1)-max(0, delta-1) if E == 0
             else 7*L+3*(g+1)+3*E-delta)
        assert H >= 4*L+g+1+E
        size = (9*d-6)*(H+E)+3*C*E+3+3*(d-1)*(2*C-1)
        if g == 1:
            assert size <= 147*L+96*E+171
            if E == 0:
                assert size <= 126*L+171
        b = size | 1
        for p in (0, 1):
            for r in {0, 1, L, 2*L, 2*L+E, max(0, delta-E-2*(g+p))}:
                if r > 2*L+E:
                    continue
                t = 2*(g+p)+E-delta+r
                if t < 0:
                    continue
                m = b-g-p-r
                assert m >= 3*L+2*E+2
                J = (3*L+t if E else 2*L+max(t, 1))
                k = m-J
                h = b-k
                assert h == g+p+r+J <= H
                assert (k-2*h-3*E-3) >= 6*E+3*C*E
                assert k-C*E-E >= 2*(h+E)+3+3*(d-1)*(3*(h+E)+2*C-1)
                assert (h+k-C*E) % 2 == 1
                assert 2*b+E-delta-r-2*k == 2*J+t
                ntests += 1
                boundary += int(h == H)
                zero += int(t == 0 and E == 0)
                maximum = max(maximum, g)
print('endpoints', ntests, 'attaining H', boundary, 't=E=0', zero,
      'largest gap', maximum)
assert zero and boundary

a = 200000
for E in (0, 2):
    N = a-3
    L = (isqrt(8*N+1)-1)//2
    L += L*(L+1) < 2*N
    assert L*(L-1)//2 < N <= L*(L+1)//2
    assert a-1 >= 3*(2+int(E > 0))*L
    assert a+1 >= 147*L+96*E+171
    assert (a+1-147-96*E-171)**2 >= 147**2*2*a
    assert 2*a >= 147**2
    print('example a', a, 'L', L, 'E', E, 'required b', 147*L+96*E+171)
