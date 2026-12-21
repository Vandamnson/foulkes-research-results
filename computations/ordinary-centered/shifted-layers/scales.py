"""Compressed schedules. Bounds on log(2) keep all arithmetic rational."""
from fractions import Fraction as F
from itertools import product


def ceil(x):
    return -(-x.numerator//x.denominator)


def check(bexp, upper, irregular):
    b = 2**bexp
    a = 3*b//4
    lo, hi = F(69, 100)*bexp, F(7, 10)*bexp
    # u = 32768 log(2), so exp(u/8) = 2^4096.
    L = 2**4096
    r = (bexp+4095)//4096
    B, C0, K, J = 10**10, 10**7, 10**13, 2**20
    A = B*r
    powers = [32800+27*i for i in range(8)]
    if upper:
        powers = sorted(bexp-i for i in powers)
    H = [2**i for i in powers]
    n = [(b//x)*2**100*(1+(i % 3 if irregular else 0)) for i, x in enumerate(H)]
    # These counts of full intervals plus height-one columns form a partition.
    area = sum(x*k for x, k in zip(H, n))
    assert sum(n) < b
    assert a*b-area-b > 2*K*b*hi
    raw = [F(b*x*k, area) for x, k in zip(H, n)]
    sizes = [int(t) for t in raw]
    for i in range(b-sum(sizes)):
        sizes[i] += 1
    assert sum(sizes) == b
    D = [F(size, x) for size, x in zip(sizes, H)]
    assert all(sizes[i] >= b//32 for i in range(8))
    assert all(H[i+1] >= J*H[i] and D[i] >= J*D[i+1] for i in range(7))
    E = H[0]//128
    before = 0
    groups = []
    for i, (size, x, d, count) in enumerate(zip(sizes, H, D, n)):
        assert x >= 2**32768*hi and d >= 2**16384
        assert x <= b//2 and min(F(x, hi), F(b, x)) >= 2**32768
        assert min(F(x, lo), F(b, x)) < 2**65536
        q, h = x//2048, x//64
        assert h == 32*q and r*L < q
        assert x-17*h >= (E if i == 0 else 2*H[i-1])
        assert 100*before < x and E+17*h+before < x
        quota = ceil(2*A*d)
        assert (count//2-2)//2 >= quota
        stacks = []
        special = prescribed = 0
        for c in range(8):
            col = size//8+int(c < size % 8)
            layers, extra = divmod(col, h)
            stacks.append(layers-L)
            special += h*L+extra
            bits = (h-1).bit_length()
            prescribed += layers+(L+1)*bits+r*layers+32*r*layers
            if extra:
                prescribed += bits+1+((extra+q-1)//q)*r
        assert min(stacks) > 7*d and prescribed < A*d//100
        assert 660*C0*hi*special*10000 < A*size
        # In these examples every test in this group has size x.
        t = ceil(F(A*size, x-before))
        assert prescribed < t <= F(11, 10)*A*d
        assert ceil(F(3*(t-prescribed), min(stacks))) < F(44, 100)*A
        assert ceil(F(200*prescribed, min(stacks)))+2*r+1 < C0*r//2
        assert 2*x*1000*C0*hi < A*size//10
        assert (t-1)*(x-before) < size*A <= t*(x-before)
        groups.append((size, x, t, prescribed, min(stacks), before))
        before += 17*h
    for i, (size, x, t, prescribed, stacks, before) in enumerate(groups):
        later = sum(row[2] for row in groups[i+1:])
        later_labels = sum(row[3] for row in groups[i+1:])
        assert ceil(F(20*later, stacks)) < A//100
        assert ceil(F(20*later_labels, stacks)) < C0*r//2
        avg = F(t*(x-before)+17*(x//64)*later, size)
        assert A <= avg <= A*F(102, 100)
    assert 660*C0*hi < K*lo/2 and A*2 < C0*lo
    assert E*3*K*hi < b*K*lo/2
    print("log2(b)", bexp, "upper", upper, "unequal", irregular,
          "groups", len(groups), "digits", r, "min D bit length",
          min(int(t).bit_length() for t in D))


for args in product((131072, 135169), (False, True), (False, True)):
    check(*args)
