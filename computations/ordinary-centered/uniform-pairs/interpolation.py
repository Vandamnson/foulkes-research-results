"""Test the mod (d+1) switches, including odd determinant signs, and the position counts."""
from itertools import permutations
from random import Random

rng = Random(702719)


def switches(eta, M):
    d, current = len(eta), eta[:]
    s = d+1
    for i in range(d-1):
        j = (current[i]-M-2-3*(s-1)) % s
        steps = [2]+[4]*j+[3]*(s-1-j)
        assert len(steps) == s
        current[i] += s*s-sum(steps)
        current[i+1] += sum(steps)
    assert all((v-M) % s == 0 for v in current)
    assert sum(current)-sum(eta) == s*s*(d-1)
    return current


nc = 0
for d in (9, 10, 11, 14, 15, 23, 32, 41, 98, 127, 256):
    s = d+1
    for _ in range(200):
        eta = [rng.randrange(10**20) for _ in range(d)]
        t = rng.randrange(10**22, 10**23)
        t += (-t-sum(eta)) % d
        M, rem = divmod(t*s+sum(eta), d)
        assert rem == 0
        wt = switches(eta, M)
        # Include all s*1 weights from the d+1 minors.
        h = s*(d-1)
        wt = [i+s*h for i in wt]
        assert sum(wt)+s*(t-(d+1)*h) == d*M
        nc += 1
print(nc, "prescribed weights including minor baselines")

# Exactly one translate contributes along the chosen direction. Check the
# separate permutation symmetrization at the orbit for both parities.
for d in (5, 6, 7, 8):
    for M in (22, 23):
        s = d+1
        c = M % s+s
        n = (M-c)//s
        assert n >= 1
        acc = base = 0
        path = []
        for pi in permutations(range(d)):
            sign = (-1)**sum(x > y for i, x in enumerate(pi) for y in pi[i+1:])
            acc += sign**(s*n+M+c)
            base += 1
            if all(y == x+1 for x, y in zip(pi, pi[1:])):
                path.append(pi)
        assert acc == base and path == [tuple(range(d))]
        print("permutation test d M signs path", d, M, acc, len(path))

count = 0
for k in (1, 2, 3, 5, 7, 11):
    for d in (63, 101, 128, 129, 172):
        s = d+1
        H = 2*k*d**(2*k+4) if k > 1 else 0
        for _ in range(120):
            m = rng.randrange(1, 10**80)
            D = rng.randrange(10**80)
            M = rng.randrange(10**80)
            eta = [v-(v-M) % s for v in (rng.randrange(s, D) for i in range(d))]
            # M can be incremented by s while preserving compatible weights.
            threshold = 100*k*k*(D+m+d*(H+d+2))
            t = (d*M-sum(eta))//s
            if k > 1:
                m += (-m-t) % k
                threshold = 100*k*k*(D+m+d*(H+d+2))
            shift = k*max(0, (threshold-t+k*d-1)//(k*d))
            M += shift*s
            t += shift*d
            assert (t+m) % k == 0 and M*d == t*s+sum(eta)
            c = D+(M-D) % s
            n = (M-c)//s
            N = [n+(c-x)//s for x in eta]
            assert 9*t <= 10*d*n and max(N) <= 2*n
            assert 10*d*max(N) <= 11*t and min(N) >= n and sum(N) == t
            assert 2+5*(d-1).bit_length() <= s
            if k > 1:
                u = (k-1)*m
                assert min(N) >= H+k*((u+d-1)//d)
                assert k*max(N) <= t-H-u
            count += 1
print(count, "near-threshold determinant budgets")
