"""Integer and rational checks for the even case of Two-letters.md."""
from fractions import Fraction as F
from math import factorial
from random import Random


def onset():
    a = 2**120
    L = 121*F('.694')
    assert sum(F('.694')**i/factorial(i) for i in range(7)) > 2
    # Cube every expression that contains the upper bound for c.
    c3 = F('1.001')**6*(1002*a*L)**2
    assert (1100*L+1)**3 < (1002*a*L)**2
    assert (F(512, a)**3)*c3 < F(9, 10**7)**3
    assert ((20*(1100*L+1)+100)/a)**3*c3 < F('.0033')**3
    assert 1 + F(1003, 1100) < 2 - F(1, 200)
    assert F(1, 6)-F(1, 200) > F(1, 7) and F(512, 7) > 73
    for g, limit in ((1, F(1, 10**8)), (2, F('.004'))):
        fixed = (2*(8*512*1003*L)**(g+2)*21*31**(g-1)
                 *F(64*512, a)**(g+1))
        assert fixed**3*c3**g < limit**3
        print('gap', g, 'reverse/forward below', limit)
    print('rational bounds at 2^120 passed')

def receiver_degrees(a, g, k, j):
    q = a+2
    if g == 1:
        assert j == a-k
        return [q-j+1, 1]
    z = a-k-j
    assert z > 0
    w, h = j//2, (z-1)//2
    assert max(w+h, j-w+z-1-h) <= q//2
    result = [q-w-2*h, q-j+w-2*(z-1-h), 0]
    assert sum(result) == 2*k+j+6
    return result


def trial(a, n, C, g, rng, stats):
    q, c = a+2, n*n
    k = rng.choice([1, 20*c-1, rng.randrange(1, 20*c)])
    j = a-k if g == 1 else rng.choice([0, 1, 30*c-1, rng.randrange(30*c)])
    z = a-k-j
    d = receiver_degrees(a, g, k, j)
    assert len(d) == g+1 and min(d) >= 0 and max(d) <= 36*c
    v = rng.choice([(a+511)//512, q, rng.randint((a+511)//512, q)])
    others = rng.randrange(min(k, n, 25))
    gamma = sorted(rng.choice([v, v, rng.randint(c+1, v)]) for _ in range(others))
    alpha = gamma+[v]
    P = rng.randint(others+1, n)
    D = c-P
    while True:
        cut = q-rng.randint(1, D)
        if cut+1 not in gamma:
            break
    shifted = [t-(t > cut) for t in gamma]
    delta = sum(t > cut for t in gamma)
    assert len(set(shifted)) == len(set(gamma))
    assert v//6-(v+7)//8+1-2*P-2 >= F(v, 64)
    x, X = [], []
    while len(x) < len(d):
        w = rng.randint((v+7)//8, v//6)
        shifted_w = w+(0 if x else delta)
        if shifted_w in shifted+X:
            continue
        if len(x)+1 == len(d) and v+sum(d)-sum(x)-w in shifted:
            continue
        x.append(w)
        X.append(shifted_w)
    y = v+sum(d)-sum(x)
    assert 2*y >= v and 5*y <= 4*v and y < cut
    assert max(X)*5 <= v and all(c < w and 8*w >= v for w in X)
    assert all(b > w for b, w in zip(x, d))
    beta = sorted(shifted+X+[y])
    assert len(beta) == len(alpha)+g+1
    assert a+g-len(beta) == k-len(alpha)+j+z-1
    assert sum(beta)-sum(alpha)+2*(j+z-1) == j+g*q
    assert max(beta) < q
    # Reverse with just the cut, ordered entries, k and (for gap two) j.
    recovered = list(beta)
    for w in X+[y]:
        assert recovered.count(w) == 1
        recovered.remove(w)
    moved = sum(w > cut for w in recovered)
    dd = receiver_degrees(a, g, k, j if g == 2 else a-k)
    old = y+sum(X)-moved-sum(dd)
    assert sorted([w+(w > cut) for w in recovered]+[old]) == alpha
    stats[0] += 1
    stats[1] += int(alpha.count(q) >= 2)
    stats[2] += int(delta > 0)
    assert (20*C+100)*c*200 < a

def introot(a, n):
    lo, hi = 0, a
    while lo+1 < hi:
        u = (lo+hi)//2
        if u**n <= a:
            lo = u
        else:
            hi = u
    return lo


def main():
    onset()
    rng = Random(551105)
    for g in [1, 2]:
        stats = [0]*3
        for e in [120, 121, 144, 192, 256, 320]:
            a = 2**e
            L = F(694*(e+1), 1000)
            n = introot(int(1002*a*L), 3)+1
            C = int(1100*L)+1
            assert 6 < C < n*n
            for _ in range(1200):
                trial(a, n, C, g, rng, stats)
        print('gap', g, 'counts: tests, repeated maxima q, shifts', *stats)
        assert stats[1] and stats[2]


if __name__ == '__main__':
    assert __debug__
    main()
