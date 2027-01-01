"""Finite stress tests of the early and late position assignments.

The clock cuts here are scaled for finite examples. This only tests
the deterministic assignment and decoding after the event holds.
"""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from math import ceil
from random import Random
from heapq import heapify, heappop, heappush


def assign(T, C, n, rng):
    xi = Fraction(1, 100000)
    t, N = 18*T, 19*T
    f = [Fraction(9, 10)]
    while f[0] >= Fraction(1, 30*T*T):
        f.insert(0, f[0]*10/11)
    f = [j*f[0]/(3*T) for j in range(1, 3*T)] + f
    f.append(Fraction(1))
    prob = [y-x for x, y in zip([0]+f, f)]
    stages = list(range(len(f)))
    last = stages[-1]
    early = [s for s in stages if prob[s]*T*T < 1]
    late = [s for s in stages if s not in early]
    assert early == list(range(len(early)))
    assert late[-1] == last
    n_early = len(early)
    # Include absent indices in the cyclic assignments. Fill the low
    # interval by a deterministic stratified set of clock values.
    cuts = list(map(float, f))
    order = list(range(T, 20*T))
    rng.shuffle(order)
    times = [rng.random() for _ in range(n)]
    for j, i in enumerate(order):
        times[i] = (j+.5)/N
    clock = [bisect_left(cuts, u) for u in times]
    # Arrange avoidance at all low indices, including absent ones.
    for i, s in enumerate(clock):
        if s < n_early and i < 23*T+(C+1)*(n_early-s):
            clock[i] = last
    # Spread the high indices over late stages. The rarity schedule
    # has artificial extra early stages to stress positions above 28T.
    queue = [(1/float(prob[s]), s, 1) for s in late]
    heapify(queue)
    for i in range(20*T, n):
        _, s, j = heappop(queue)
        clock[i] = s
        heappush(queue, ((j+1)/float(prob[s]), s, j+1))
    for s in early[::23]:
        i = 24*T+(C+1)*(n_early-s)
        if i < n:
            clock[i] = s
    # Remove low and high exceptions before sorting the interval.
    exc = {0, order[1], 20*T, 20*T+2}
    cap = {s: ceil((1+xi)*N*prob[s]+C) for s in late[:-1]}
    cap[last] = N-len(set(order)&exc)-sum(cap.values())
    assert cap[last] >= (1+xi)*t*prob[last]+C
    ranks = {s: n_early-s for s in early}
    pos = {s: range(22*T+(C+1)*(j-1), 22*T+(C+1)*j) for s, j in ranks.items()}
    left = [i for i in order if i not in exc]
    for s in late:
        pos[s] = left[:cap[s]]
        left = left[cap[s]:]
        assert all(clock[i] >= s for i in pos[s])
    assert not left
    target = {}
    for s in stages:
        for i in pos[s]:
            assert i not in target
            target[i] = s
    pairs = {}
    for i in range(20*T):
        pairs[i] = i, 0
    for j, i in enumerate(sorted(i for i in exc if i >= 20*T)):
        pairs[i] = 20*T+j, 0
    count = Counter()
    steps = [((1+xi)*p+Fraction(C, t)).as_integer_ratio() for p in prob]
    assert all(len(pos[s]) >= (1+xi)*prob[s]*t+C for s in stages)
    for i in range(20*T, n):
        s = clock[i]
        # Evaluate the prefix bound before increasing its count.
        num, den = steps[s]
        if count[s]*den > num*(i-t):
            return None
        visit, offset = divmod(count[s], len(pos[s]))
        count[s] += 1
        if i not in exc:
            pairs[i] = pos[s][offset], visit+1
    assert len(set(pairs.values())) == len(pairs) == n
    for i, (p, c) in pairs.items():
        assert p <= i and p < 30*T+(C+1)*len(stages)
        if p >= 28*T:
            assert i-p >= T and clock[i] in early
        if c:
            assert c*t <= i and target[p] == clock[i]
    assert any(p >= 28*T for p, c in pairs.values())
    return n, sum(clock[i] < n_early and i not in exc for i in range(20*T, n)), max(c for p, c in pairs.values())


def main():
    rng = Random(291)
    results = []
    for T in (4000, 5000):
        for _ in range(2):
            for trial in range(2):
                out = assign(T, 2, 57*T, rng)
                if out:
                    results.append(out)
                    break
            else:
                raise AssertionError("no admissible prefix sample")
    assert all(c > 0 and max_color > 1 for n, c, max_color in results)
    print("list count =", len(results))
    print("indices recovered =", sum(n for n, _, _ in results))
    print("early high indices =", sum(c for _, c, _ in results))
    print("largest pass number =", max(z for _, _, z in results))


if __name__ == "__main__":
    main()
