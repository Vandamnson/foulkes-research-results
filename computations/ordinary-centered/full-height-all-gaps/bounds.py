"""Arithmetic, endpoint and simultaneous-size checks, with no representation theory."""
from math import comb
from random import Random

assert __debug__


def ceil_div(n, d):
    return (n+d-1)//d


def profiles(B, H, t=0, beta=0, gamma=0, least=1):
    yield t, beta, gamma
    for x in range(least, min(H, B-beta)+1):
        yield from profiles(B, H, t+1, beta+x, gamma+x//2, x)


def test(a, B, H, j, t, beta, gamma, w):
    q = a+H+1
    assert j >= t and beta >= 2*gamma and gamma+t <= beta <= B
    small = j+beta+w <= B
    n0 = max(t, 4)
    p = 0 if (small or j <= n0) else j-n0-((j-n0-1) % 2)
    n = j-p
    D = 2*(n+gamma)
    N = a-B+beta
    Q = n-t
    assert N >= D and D <= 2*n+B
    if small:
        assert N-w >= 2*j and p == 0
    else:
        assert Q <= 5 and 2*N-a+j > 3*(2*Q-1)
    if p:
        assert p%2 and p <= j-t and n in (n0, n0+1)
        if p > 1:
            assert ceil_div(q,p)+H < q-p
        assert B-beta-n-w < p
        R = D
        pair = tuple(sorted((p,D)))
    else:
        z = j+gamma
        R = z+1
        pair = (z-1, z+1)
    M = min(D, max(H+2, 2*ceil_div(D,2*(n//2))))
    slack = q-R-(ceil_div(q-D,n)+M+H)
    assert slack > 0, (a,B,H,j,t,beta,gamma,w,p,n,D,slack)
    assert pair[0] >= 1 and pair[0] < pair[1] <= a
    return p, D, pair, slack


def ranges():
    tested = shared = 0
    tight = 100
    for B in range(2,19):
        for H in sorted({1, B//2, max(1, B//3)}):
            a = max(3*B, 2*B+22)
            assert comb(a-B,B) > a-1
            classes = {}
            for t, beta, gamma in sorted(set(profiles(B,H))):
                for j in range(max(2,t), a+1):
                    cut = B-j-beta
                    for w in {0, a-j, max(0,cut), max(0,cut+1)}:
                        if w > a-j:
                            continue
                        p, D, pair, slack = test(a,B,H,j,t,beta,gamma,w)
                        record = classes.setdefault(pair, (p, D, set()))
                        assert record[:2] == (p, D)
                        record[2].add(j)
                        tight = min(tight, slack)
                        tested += 1
            shared += sum(len(val[2]) > 1 for val in classes.values())
    print("boundary profiles, readings shared by different counts, least strict margin",
          tested, shared, tight)


def stress():
    rng = Random(8513)
    count = 0
    minimum = 10**9
    for _ in range(50000):
        B = rng.randint(2,5000)
        H = rng.randint(1,B//2)
        a = max(3*B,2*B+22)+rng.choice([0,1,2,B,4*B])
        j = rng.randint(2,a)
        left, beta, gamma, t = B, 0, 0, 0
        for i in range(rng.randint(0,j)):
            if not left:
                break
            d = rng.randint(1,min(left,H))
            left -= d
            beta += d
            gamma += d//2
            t += 1
        w = rng.randint(0,a-j)
        *_, margin = test(a,B,H,j,t,beta,gamma,w)
        minimum = min(minimum, margin)
        count += 1
    print("seeded larger profiles, least strict margin", count, minimum)


if __name__ == "__main__":
    ranges()
    stress()
