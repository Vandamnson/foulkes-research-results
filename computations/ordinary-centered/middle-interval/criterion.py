"""Check the finite condition on a partition given by its distinct parts.

Rows three through a may be zero-padded on input. Use (length, count)
pairs, in decreasing order. The value True certifies the hypotheses
of the proposed inequality, never a negative conclusion.
"""
from fractions import Fraction as Q


def parameters(a, b, A, B, rows, H):
    assert a >= 4 and b > a and A >= B > a
    assert all(v >= 0 and c > 0 for v, c in rows)
    assert all(v >= w for v, w in zip([B]+[i for i, n in rows],
                                     [i for i, n in rows]))
    assert A+B+sum(v*c for v, c in rows) == a*b
    pad = a-2-sum(c for v, c in rows)
    assert pad >= 0 and 0 < H <= a
    z = a-H
    total = sum(abs(v-z)*c for v, c in rows)+pad*z
    L = 1+Q(B-z+total+(b-a+1)*z, a)
    F = b-a+1+pad+sum(c for v, c in rows if v*32 < 31*a)
    return L, F


def passes(a, b, A, B, rows, H):
    L, F = parameters(a, b, A, B, rows, H)
    return 128*L <= H and 32*H <= a and 4096*F*F <= a


def gain_factor(a, b, A, B, rows, H):
    """Upper factor for (S-C)/(T-C) when the latter increment is positive."""
    assert passes(a, b, A, B, rows, H)
    L, F = parameters(a, b, A, B, rows, H)
    assert A-a*(b-a) >= a*H-a*L >= B
    c = Q(F**2, a)
    return 2016*c/(1-60*c)**2


def example(a, t, H):
    assert a % 2 == H % 2 == 1 and t >= 0
    b, B, q, z = a+1, 2*a, 2*((3*a)//4), a-H
    A = a*b-B-q-(a-3-t)*z
    assert A == (a-3)*H+2*a-q+t*z
    assert all(v % 2 == 0 for v in (A, B, q, z, b))
    rows = [(q, 1), (z, a-3-t)]
    L, F = parameters(a, b, A, B, rows, H)
    if 32*H <= a:
        assert (L, F) == (1+Q(B+q+t*z, a), 2+t)
    hit = passes(a, b, A, B, rows, H)
    if hit:
        assert 0 < gain_factor(a, b, A, B, rows, H) < 1
    return hit


def arithmetic():
    # Uniform upper bounds used in the proof. The constants are rational.
    assert Q(128*31, 32) == 124
    assert 1/(Q(1, 2)-Q(1, 124)) <= Q(205, 100)
    assert 1/(1-Q(1, 248)) <= Q(11, 10)
    assert max(1+Q(205, 100)*2, Q(205, 100)*Q(5, 2), Q(33, 10)) <= Q(52, 10)
    assert Q(11, 10)*32*16 <= 564
    bad = Q(728, 10*128)+Q(564, 4096)
    assert bad < Q(3, 4)
    assert Q(1, 7)+Q(2, 128) < Q(159, 1000)
    assert Q(159, 1000)+Q(1, 3)+Q(1, 124*32) < Q(1, 2)
    ratio = Q(2016, 4096)/(1-Q(60, 4096))**2
    assert ratio < 1
    print("rejected list fraction bounded by", bad)
    print("remaining source / available target bounded by", ratio)
    tests = 0
    for F in range(2, 161):
        a = 4096*F**2
        assert Q(a, 12)-1-8*F >= Q(a, 14)
        for k in range(1, F+1):
            assert Q(a, 8*k)-1-4*F >= Q(a, 10*k)
            if k >= 2:
                assert Q(a, 8)-2-8*F >= Q(a, 10*k)
            gain = Q(a, 14)*Q(a, 10*k)**(k-1)
            cost = 6*k*F*(6*F)**k  # worst g=k
            assert 4*cost/gain == Q(2016*k*F*F, a)*Q(60*k*F, a)**(k-1)
            tests += 1
    print("exact choice and record bounds tested =", tests)


def main():
    arithmetic()
    assert example(18465, 0, 577)
    assert not example(18463, 0, 577)
    assert example(524321, 0, 16385)
    cases = 0
    for t in list(range(501))+[1000, 10000, 10**6]:
        H = 128*t+577
        start = max(32*H, 4096*(t+2)**2)+1
        assert example(start, t, H)
        assert not example(start-2, t, H)
        for a in (start, 3*start, start*start):
            for h in (H, 2*((a-32)//64)+1):
                assert h >= H and example(a, t, h)
                cases += 1
    print("family tests passed =", cases)
    print("first odd input with t=0 and H=577 under (1) =", 18465)


if __name__ == "__main__":
    main()
