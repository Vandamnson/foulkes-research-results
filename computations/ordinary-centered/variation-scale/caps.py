"""Test the extra cap against integral weight changes and the area bound."""
from itertools import combinations_with_replacement
from random import Random
from math import isqrt
from decoder import cap


def elementary_grid():
    # Discrete convexity of excess, monotonicity, and placement costs.
    rng = Random(83193)
    ct = 0
    for k in (1, 17, 257, 40000, 10**20):
        threshold = 1000*k
        inputs = set(range(0, 75))
        for v in (2*k, threshold):
            inputs.update(i for i in range(v-5, v+9) if i >= 0)
        for _ in range(80):
            inputs.add(rng.randrange(100000*k))
        for v, w in combinations_with_replacement(sorted(inputs), 2):
            change = rng.randrange(1+w-v)
            a, b = v+change, w-change
            assert max(0, a-threshold)+max(0, b-threshold) <= max(0, v-threshold)+max(0, w-threshold)
            assert 0 <= cap(v, k) <= cap(w, k) and 100*cap(w, k) <= 88*w
            ct += 1
    print("pair redistributions =", ct)


def example(k, a, t, g, large):
    # The shape has b even, two long rows, a controlled upper outlier,
    # t empty rows and two lower lengths. Choose q to allow signed offsets.
    assert a % 2 == g % 2 == 1 and k % 2 == 1
    b = a+g
    B = a*(k+1)
    z = a-3*k
    q = a+2*(a//5)-1
    high = q if large else z
    count = a-3-t
    A = a*b-B-high-count*z
    assert A >= B >= high >= z and z % 2 == high % 2 == A % 2 == B % 2 == b % 2 == 0
    area = high-z+t*z
    # K=B-a-1. Use k-1 as a lower integer threshold for k_actual.
    K = a*k-1
    T = isqrt(K*(a*(1+g)+area)//(a*a))
    assert 1000*T < k and 3*k <= 200*(k-1)
    blocks = [(a-high, 1), (a-z, count), (a, g+t)]
    threshold = 1000*(k-1)
    assert sum(v*w for v, w in blocks) == A+B-2*a
    assert sum(w*max(0, v-threshold) for v, w in blocks) <= g*a+area
    # Apply an exact averaging transfer from the added row to the
    # deficient high part when its available degree would be negative.
    if a-high < 0:
        blocks = [(0, 1), (a-z, count), (a, g+t-1), (2*a-high, 1)]
    assert min(v for v, w in blocks) >= 0
    # Use a larger integer baseline and smaller threshold as upper bounds.
    charged = sum((88*min(v, 2*k)//100 + max(0, v-threshold)//100)*w
                  for v, w in blocks)
    assert charged*100 <= 176*k*a+g*a+area
    slack = 2*(B-high)-2*a*(T//100)-charged-114*T*b-a*(k//40)
    assert slack*100 >= 18*K
    for v, w in blocks:
        if v >= 1000*T:
            reserved = 114*T+2*(T//100)+(k//40 if 10*v >= 19*(k-1) else 0)
            assert cap(v, k)+reserved <= v
    return slack*100//K


def main():
    elementary_grid()
    results = []
    for power in (11, 15, 25, 40):
        k = 10**power+1
        for a in (k**2, k**4, 3**(power*20)):
            for g, t, large in ((1, 0, False), (1, 15, True), (17, 99, True)):
                results.append(example(k, a, t, g, large))
    print("compressed large shapes =", len(results))
    print("minimum lower bound for slack as a percentage of K =", min(results))


if __name__ == "__main__":
    main()
