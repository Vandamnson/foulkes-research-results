"""One-step dimensions, exponent gains and the center congruence."""
from math import comb
from random import Random


def sector(f, s, i):
    return comb(f+s+i-1, f-1)


def check(f, s, k):
    t, m = f-1, s-1
    diffs = []
    for i in range(4):
        x0, x = sector(t, m, i), sector(f, s, i)
        assert x >= 3*x0
        diffs.append(x-x0)
    assert diffs[1] >= 8
    assert comb(k, 2)*diffs[3] >= k
    assert k*min(diffs[2], diffs[0]) >= f
    assert comb(k, 2)*diffs[1] >= k and k*diffs[1] >= 1
    assert comb(k, 2)*(sector(f, s, 2)-2) > k*f
    gain3 = diffs[3]*comb(k, 3)-(k+1)//2-f*f-k*k-2-comb(t, 2)
    assert gain3 > 0
    return gain3


def scalars(rng):
    t, g = rng.randint(2, 12), rng.randint(1, 7)
    m = rng.randint(0, 14)
    f, s = t+g, m+g
    if f < 5 or s < 3:
        return False
    k = rng.randint(3, 25)
    a = 10**12+rng.randrange(1000)
    a += 1-(a+g+m)%2
    p, b = a+g+m, a+g
    J = rng.randrange(10**11, 2*a)
    H, E = rng.randrange(400), rng.randrange(400)
    delta = f*p-s*b-J+E
    if delta < 0:
        return False
    assert delta+m*a+J-E == t*p
    T = sector(f, s, 0)
    pairs = comb(k, 2)*sector(f, s, 2)
    n, x = rng.randint(1, 10000), rng.randint(0, 10000)
    ok = []
    for Q in [pairs-1, pairs]:
        count = n+Q+T
        x1 = x+2*Q-k*f
        for i in range(1, k+1, 2):
            l = rng.randrange(1000)
            x1 += i*l
            count += l
        e = s*count+x1+H-E
        left = f*p-delta-e-(s+1)*(J-H-x1)
        assert left == s*(b-count-J+H+x1)
        correct = (x1+H-count-J+b)%2 == 0
        assert correct == (left % (2*s) == 0)
        ok.append(correct)
    assert sum(ok) == 1
    return True


if __name__ == "__main__":
    tests = [check(f, s, k) for f in range(5, 50) for s in range(3, 44)
             for k in [3, 4, 5, 10, 20, 168, 999]]
    print("one-step lists", len(tests), "least surplus using triples", min(tests))
    for f in range(5, 45):
        for k in range(3, 401):
            missing = comb(f, 3)+comb(f-1, 2)+2*(f-2)+2
            assert missing*comb(k, 2) > f*f-f+k*k-k
            assert comb(f+3, 4)*(k-2+comb(k-2, 3)) > k*k-k
            assert comb(f+3, 4)*(1+comb(k-2, 2)) > k*k-k
    print("stabilizer dimension tests", 40*398)
    rng = Random(17129)
    print("central action trials", sum(scalars(rng) for _ in range(30000)))
