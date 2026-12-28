"""Boundary cases for the hooks of U_3, using polynomiality on residues."""
import sys
sys.path.insert(0, "../odd-exterior")
from gaussian import G, mul, diff
assert __debug__


def U(i):
    return (1,)*(i+1)


def mu(f, i):
    j = (len(f)-1-i)//2
    return 0 if j < 0 or (len(f)-1-i) % 2 else f[j]-(f[j-1] if j else 0)


def hook(v, l):
    f = G(3, v)
    for j in range(1, l+1):
        f = diff(mul(G(3, v-j), G(j, 4-j)), f)
        while f and f[0] == 0:
            f = f[1:-1]
    return f


def cubic(v, l):
    f = hook(v, l)
    return mu(f, 2)+mu(f, 6)-mu(f, 0)


def quartic(n, j):
    return mu(G(4, n), j)-mu(G(4, n), 0)


def quintic(n):
    return mu(G(5, n), 4)-mu(G(4, n+1), 0)


def certify(f, start, stride, period, degree):
    assert start < 40 and period % stride == 0
    count = 0
    for v in range(start, 40, stride):
        assert f(v) >= 0
        count += 1
    for v in range(40+start % stride, 40+period, stride):
        data = [f(v+period*j) for j in range(degree+2)]
        count += len(data)
        for _ in range(degree+1):
            assert data[0] >= 0
            data = [b-a for a, b in zip(data, data[1:])]
        assert data == [0]
    return count


def test():
    for l in range(4):
        start = (2, 4, 4, 6)[l]
        count = certify(lambda v: cubic(v, l), start, 2, 12, 1)
        print("hook leg", l, "evaluations", count)
    print("quartic at four", certify(lambda n: quartic(n, 4), 1, 1, 12, 2))
    print("odd quartic at six", certify(lambda n: quartic(n, 6), 3, 2, 12, 2))
    print("quintic", certify(quintic, 8, 2, 120, 3))
    assert list(hook(2, 1)) == [1, 1, 2, 1, 1]
    assert list(hook(4, 3)) == [1]
    q = diff(mul(hook(4, 2), (1, 1, 2, 2, 2, 1, 1)), mul(hook(4, 2), U(4)))
    result = [mu(q, j) for j in range(0, 13, 2)]
    print("auxiliary product from zero to twelve", result)
    assert result == [1, 1, 3, 2, 2, 1, 1]
    for s in (5, 7, 9):
        a, b = s+2, s+3
        F = diff(mul(G(a, 3), G(s, 3)), mul(G(b, 2), G(s, 4)))
        for v in range(2, s, 2):
            for w in range(1, s-v-2):
                l = s-v-2*w-1
                if 0 <= l < min(v, 4):
                    C = mu(mul(F, hook(v, l)), 0)
                    print("scalar at x=2", (s, v, w, l), C)
                    assert C >= 0


if __name__ == "__main__":
    test()
