"""Test the projective ordering factors and determinant assignments."""
from itertools import combinations, permutations
from random import Random
P = 1000000007
rng = Random(654321)


def det(rows):
    a = [list(v) for v in rows]
    ans = 1
    for j in range(len(a)):
        for k in range(j, len(a)):
            if a[k][j]:
                break
        else:
            return 0
        if k != j:
            ans = -ans
            a[k], a[j] = a[j], a[k]
        s = a[j][j]
        ans = ans*s % P
        a[j] = [v*pow(s, -1, P) % P for v in a[j]]
        for i in range(j+1, len(a)):
            a[i] = [(v-a[i][j]*w) % P for v, w in zip(a[i], a[j])]
    return ans % P


def inspect(k):
    d = k+3
    ps = [[1]+[rng.randrange(P) for _ in range(k-1)] for _ in range(d)]
    A = [[rng.randrange(P) for _ in range(k)] for _ in range(k)]
    transformed = [[sum(x*y for x, y in zip(p, col)) % P
                    for col in zip(*A)] for p in ps]
    assert det(A)
    from functools import lru_cache

    @lru_cache(None)
    def bracket(t):
        r = det([ps[i] for i in t])
        assert r and det([transformed[i] for i in t]) == r*det(A) % P
        return r

    def ratio(order):
        base = order[:-4]
        a, b, c, e = order[-4:]
        return (bracket(base+(a, b))*bracket(base+(c, e)) *
                pow(bracket(base+(a, c))*bracket(base+(b, e)), -1, P)) % P

    sets = list(combinations(range(d), k+2))
    values = {s: ratio(s) for s in sets}
    tests = 0
    for order in permutations(range(d), k+2):
        v = ratio(order)
        for s in sets:
            if set(s) != set(order):
                tests += 1
                assert v != values[s]
    survivors = [pi for pi in permutations(range(d)) if all(
        set(pi[i] for i in s) == set(s) for s in sets)]
    assert survivors == [tuple(range(d))]
    print(f"k={k} d={d} projective exclusions={tests} survivors={len(survivors)}")


def codecheck(d):
    digits = [{i for i in range(d) if i >> j & 1}
              for j in range((d-1).bit_length())]
    survivors = 0
    for pi in permutations(range(d)):
        if all({pi[i] for i in block} == block for block in digits):
            survivors += 1
    assert survivors == 1
    # Each extra label may initially choose any row, even a repeated one.
    # The all-extra determinant first fixes the support, then the binary tests.
    total = 0
    for size in range(1, d+1):
        for block in combinations(range(d), size):
            passed = []
            for order in permutations(block):
                jp = dict(zip(block, order))
                if all({jp[i] for i in t.intersection(block)} ==
                       t.intersection(block) for t in digits):
                    passed.append(order)
            total += 1
            assert passed == [block]
    print(f"d={d} digit survivors={survivors} extra subsets checked={total}")


def division(k, d):
    H = 2*k*d**(2*(k+2))
    for _ in range(200):
        M = rng.randrange(10**14)
        D = rng.randrange(10**14)
        t = 100*k*k*(D+M+d*(H+d+1))
        t += (-t-M) % k
        u = k*M-M
        assert 9*t//(10*d) > H+k*((u+d-1)//d)
        assert 11*t*k <= 10*d*(t-H-u)
    # Check determinant completion on reduced instances by actual grouping.
    for _ in range(200):
        counts = [0]*d
        for _ in range(rng.randrange(1, 60)):
            for i in rng.sample(range(d), k):
                counts[i] += 1
        while sum(counts):
            assert max(counts)*k <= sum(counts)
            for i in sorted(range(d), key=counts.__getitem__, reverse=True)[:k]:
                assert counts[i]
                counts[i] -= 1


for k in (2, 3, 4, 5):
    inspect(k)
for d in (4, 5, 6, 7, 8):
    codecheck(d)
for k in range(2, 10):
    for d in (128, 129, 256):
        division(k, d)
print("allocation bounds and grouped completions verified on 4800 samples each")
