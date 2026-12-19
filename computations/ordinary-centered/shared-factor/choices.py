"""Check profile allocations and both matching estimates in Matching.md."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sum-bound"))
from characters import partitions


def estimate(a, b, d):
    D = d-a
    s = 2*a//3
    Q = (isqrt(8*D+1)-1)//2
    A = (s-1)//2-1-Q
    J = D//s
    assert a >= 12 and b < d <= 2*b-a-8
    return A, J


def sums(a, R, m):
    k = (3*R+4*a-1)//(4*a)
    z, v = divmod(R, k)
    return (a,)*m+(z,)*(k-v)+(z+1,)*v


def pairs(a, S, equal):
    end = S//2 if equal else (S-1)//2
    return [(x, S-x) for x in range(max(2, S-a+1), end+1)]


def audit():
    c = small = 0
    for a in range(12, 300):
        s = 2*a//3
        for S in range(s, (4*a+2)//3+1):
            choices = pairs(a, S, False)
            assert len(choices) >= (s-1)//2-1
            assert len({x for pair in choices for x in pair}) == 2*len(choices)
        # Test the forward and reverse slot-count calculations at the
        # smallest allowed R0 and several other offsets.
        for offset in [10, 11, a+5]:
            e = 4*a
            b = offset+a+e-1
            counts = Counter()
            for L in range(1, e+1):
                R = b+1-a-L
                E = e-L
                k = len(sums(a, R, 0))
                if R <= s:
                    z = (isqrt(1+8*E)+1)//2
                    assert len(pairs(a, R, True))-z >= 2
                    assert k == 1 and E < a-2
                    small += 1
                else:
                    ss = sums(a, R, 0)
                    assert s <= min(ss) <= max(ss) <= (4*a+2)//3
                for m in range(min(L, E//(a-2))+1):
                    n = 1+L+m+2*k
                    counts[n, m+k] += 1
                    c += 1
            assert all(v <= (1 if h == 1 else 2) for (_, h), v in counts.items())
    print('count tests', c, 'small', small)


def exhaustive(a, b, e):
    d = b+1+e
    A, J = estimate(a, b, d)
    assert A >= 4*J
    incoming = Counter()
    edge = defaultdict(set)
    sources = defaultdict(set)
    paths = 0
    for pi in partitions(e, e, a-1):
        old = tuple(t+1 for t in pi)
        R = b+1-len(old)-a
        m = old.count(a)
        kept = tuple(t for t in old if t != a)
        total = sums(a, R, m)
        small = 3*R <= 2*a

        def extend(i, row, value):
            nonlocal paths
            if i == len(total):
                out = tuple(sorted(row+(a,)))
                assert sum(out) == d
                edge[old].add(out)
                sources[out].add(old)
                incoming[out] += value
                paths += 1
                return
            choices = [(x, y) for x, y in pairs(a, total[i], small)
                       if x not in row and y not in row]
            assert len(choices) >= (2 if small else A)
            for x, y in choices:
                extend(i+1, row+(x, y), value/len(choices))

        extend(0, kept, Fraction(1))
    assert sum(incoming.values()) == len(edge)
    assert max(incoming.values()) <= Fraction(1, 2)

    # Construct an actual doubled matching separately by alternating paths.
    used = {}

    def add(key, seen):
        for out in sorted(edge[key[0]]):
            if out in seen:
                continue
            seen.add(out)
            if out not in used or add(used[out], seen):
                used[out] = key
                return True
        return False

    for v in edge:
        for copy in range(2):
            assert add((v, copy), set())
    assert len(used) == 2*len(edge)
    print('a b d', a, b, d, 'inputs outputs paths', len(edge), len(incoming), paths,
          'max mass', max(incoming.values()), 'multi-input outputs',
          sum(len(v) > 1 for v in sources.values()))


if __name__ == '__main__':
    audit()
    for a, b, d in [(98, 206, 306), (240, 600, 952), (500, 2000, 3492)]:
        A, J = estimate(a, b, d)
        assert A >= 4*J
        print('a b d', a, b, d, 'A 4J', A, 4*J)
    exhaustive(60, 83, 14)
    exhaustive(96, 189, 12)
    exhaustive(126, 296, 7)
