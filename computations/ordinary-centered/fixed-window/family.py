"""Padded row lengths, cyclic pair placement and exponent differences."""
from math import comb, isqrt


def B(t, m, K):
    return sum(comb(t+m+i-1, m+i)*comb(K, i) for i in range(0, K+1, 2))


def check(a, b, r, K, m, q, w, bottom, minors=False):
    p = b+m
    n = a-r-q-1
    groups = [(p+K+w, 1), (p+K, q-1), (p, n), (p-w, 1),
              (bottom, r-1), (0, 1)]
    assert all(x >= 0 and x % 2 == 0 and h >= 0 for x, h in groups)
    assert all(x >= y for (x, _), (y, _) in zip(groups, groups[1:]))
    assert sum(h for x, h in groups) == a and sum(x*h for x, h in groups) == a*b
    assert sum(h*(max(0, p-x)+max(0, x-p-K)) for x, h in groups[:-2]) == 2*w
    assert sum(h*max(0, b+r-2-x) for x, h in groups[:-2]) >= (r-2-m)*(n+1)
    assert p-w >= bottom
    assert b % 2 == 0
    if minors:
        count = [0]*a
        pos = 0
        height = 0
        for (x, h), (y, _) in zip(groups, groups[1:]):
            height += h
            for _ in range((x-y)//2):
                indices = {(pos+j) % a for j in range(height)}
                assert len(indices) == height
                for i in indices:
                    count[i] += 1
                pos = (pos+height) % a
        assert count == [b//2]*a and pos == 0
    f = r+b-a
    loss = 3+K//2+f*f+K*K+comb(r, 2)
    power = B(f, m+b-a, K)-B(r, m, K)-loss
    assert power > 0
    return power


def general(g, r, K, v):
    b = 2*K*(r-1)*v
    a = b-g
    q = 3*(r-1)*v
    assert 3*K < 5*K-6
    return check(a, b, r, K, 0, q, 2*isqrt(v), b-K*v, v <= 2 and r*K <= 65)


def adjacent(v):
    b = 12*v
    return check(b-1, b, 7, 4, 2, 6*v+4, 2*isqrt(v), 6*v, v <= 20)


if __name__ == "__main__":
    for g in (2, 4):
        exps = [general(g, r, K, v) for v in range(1, 101)
                for r in range(4, 14) for K in range(4, 20, 2)]
        print("gap", g, "members", len(exps), "least exponent", min(exps))
    assert general(2, 4, 4, 1) == 1080 and general(4, 4, 4, 1) == 16874
    data = [adjacent(v) for v in range(3, 10003)]
    assert len(set(data)) == 1
    print("adjacent members", len(data), "exponent", data[0])
