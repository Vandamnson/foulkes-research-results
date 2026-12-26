"""Check the one-row, two-row and unshifted assignments, and capacities."""
from math import comb
from itertools import product
from fractions import Fraction as Q


def capacities():
    n = 0
    for d in range(5, 101):
        r = d-1
        G = comb(2*d-3, d-1)
        old = comb(2*r-3, r-1)
        loss = r*(r-1)//2+(old-1 if r >= 5 else 0)
        assert G-d*d-1 > loss
        assert d-2 >= 1+(d-2).bit_length()
        for p in range(d, d+70):
            cap = comb(p+d-2, d-2)-(d-1)
            present = comb(p+d-2, d-1)-1
            prev = comb(p+d-3, d-2)
            assert present >= cap
            assert cap-prev == comb(p+d-3, d-3)-(d-1) > 0
            n += 1
    print("fixed capacities", n, "dimensions", 96)
    for r in range(2, 8):
        d = max(5, r+1)
        one = comb(2*r-2, r-1)
        k = 6
        while True:
            p = d-2+k
            spare = comb(p+d-2, d-2)-(d-1)-comb(2*r-3+k, r-1)
            if spare >= one*(one+4):
                break
            k += 2
        print("r d even block", r, d, k)
    count = 0
    for d in (32, 41, 64, 100):
        for r in (2, 4, 7):
            for p in (d-r, d, d+5, 2*d, d*d):
                def high(t, v):
                    return sum(comb(t, i)*comb(v-1, i-1)
                               for i in range(d//4+1, min(t, v)+1))
                b = min(high(d-2, p), high(d-1, p), high(d, p-1))
                assert b > comb(p-d+2*r-1, r-1)
                count += 1
    print("growing capacity tests", count)


def budget():
    a0 = 10**9
    tally = [0, 0, 0]
    for r, g in [(4, 1), (2, 3), (3, 4), (5, 1), (8, 3), (6, 32), (4, 98)]:
        d = r+g
        s = d-2
        a = a0+s%2
        b, c = a+g, a+s
        for u, v in product(range(1, 19), range(19)):
            if v > u:
                continue
            delta = [a*u//20, a*v//20]+[0]*(r-2)
            z = [x-y for x, y in zip(delta, delta[1:]+[0])]
            D = sum(delta)
            for E, frac in product((0, 300), (0, 1, 5, 9, 10)):
                J = 2*a+r*s+E-D
                n = (J//2)*frac//10
                P, X = s*n+J-E, b-n
                B = d*delta[0]-D-s*X
                assert P+s*X == d*c-D and B == P-d*(c-delta[0])
                if B < -s*a//10000:
                    k, t = 0, 0
                elif u > v:
                    k, t = 1, max(B, 0)//(d-1)+a//100
                else:
                    k, t = 2, a//100
                tally[k] += 1
                q = t//(2*s)*(2*s)
                assert q <= z[k-1]
                base = [x//(2*s)*(2*s)-q*int(i == k) for i, x in enumerate(z, 1)]
                assert min(base) >= 0
                bottom = [sum(base[i:]) for i in range(r)]
                X0 = sum((d-i)*x//s for i, x in enumerate(base, 1))
                assert s*X0 == d*bottom[0]-sum(bottom)
                assert X-X0 >= a//10000
                assert P+D-sum(bottom)+s*(X-X0) == d*(c-bottom[0])
                if k == 1:
                    assert q*(d-1) < P
                if k == 2:
                    assert frac == 10 and 2*(d-1)*q < d*n
                if k:
                    # Trace-free difference compensated by the auxiliary.
                    v0 = Q((d-k)*q, d)
                    assert k*v0 == (d-k)*(q-v0)
    print("unshifted / one / two assignments", *tally)


if __name__ == "__main__":
    capacities()
    budget()
