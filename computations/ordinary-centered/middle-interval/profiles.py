"""Stress the common lists, transfer choices and decoding in Section 3.

The synthetic outside profiles exercise collisions and all shift types.
They are tests of the combinatorial step only.
"""
from collections import Counter
from itertools import product
from random import Random


def regions(a, H):
    out = [(0, (H+1)//2), ((3*H+1)//2, 2*H)]
    r = 2*H
    while 8*r <= a:
        out.append((r, 2*r))
        r *= 2
    assert out[-1][0]*16 > a
    return out


def move(d, ends, g):
    if d < ends[0]:
        return d+g
    for i, l in enumerate(ends):
        if l <= d < l+g:
            assert i+1 < len(ends)
            return ends[i+1]+d-l
    return d


def undo(d, ends, g):
    if d < ends[0]+g:
        return d-g
    for i in range(1, len(ends)):
        if ends[i] <= d < ends[i]+g:
            return ends[i-1]+d-ends[i]
    return d


def split(v, k):
    b, r = divmod(v, k)
    return tuple(b+(j < r) for j in range(k))


def amount_base(old, ends, g, k):
    out = [0]*k
    for d in old:
        for j, v in enumerate(split(move(d, ends, g)-d, k)):
            out[j] += v
    return out


def rank_values(a, output):
    # output and all internal coordinates are deficits, except for the
    # ordered low degree list.
    markers = sorted({d for d in output if a <= 4*d and 3*d < a})
    low = sorted({a-d for d in output if 2*d > a})
    return markers, low


def decode(a, output, ends, g, record):
    old_excess, mark, ranks = record
    k = len(ranks)
    markers, low = rank_values(a, output)
    w = markers[mark]
    receiver = [low[j] for j in ranks]
    rest = list(output)
    rest.remove(w)
    for r in receiver:
        rest.remove(a-r)
    old = [undo(d, ends, g) for d in rest]
    base = amount_base(old, ends, g, k)
    amounts = tuple(v-u for u, v in zip(base, receiver))
    return sorted(old+[-old_excess]+[a]*(k-g)), w, amounts


def trial(rng, a, H, g, k):
    ends = [rng.randint(lo, hi-g) for lo, hi in regions(a, H)]
    old = [-1, -1, -1, -1, 0, 0]
    for i, l in enumerate(ends):
        if i < len(ends)-1 and 32*ends[i+1] < a*g:
            old.extend([l, l, l+g-1])
        if l > 0:
            old.append(l-1)
        old.append(l+g)
    old += [a-1, a-1, a-2, 2*a//7, 2*a//7]
    old = [d for d in old if d < 3*H//4 or 2*d >= 3*H]
    shifted = [move(d, ends, g) for d in old]
    for d in set(shifted):
        assert 0 <= d < a and (d < 3*H//4 or 2*d >= 3*H)
        assert len({o for o, n in zip(old, shifted) if n == d}) == 1
    base = amount_base(old, ends, g, k)
    if 7*sum(base) > a*g or max(base)*1000 >= 159*a:
        return 0
    cases = 0
    for d in sorted({1, g}):
        for _ in range(5):
            marker = rng.randrange((a+3)//4, (a+2)//3)
            if marker in shifted:
                continue
            cuts = sorted(rng.sample(range(1, marker+d), k-1))
            jumps = tuple(y-x for x, y in zip([0]+cuts, cuts+[marker+d]))
            receivers = [n+c for n, c in zip(base, jumps)]
            if len(set(receivers)) < k or any(a-v in shifted for v in receivers):
                continue
            assert 0 < min(receivers) and 2*max(receivers) < a
            assert all(2*n < a for n, o in zip(shifted, old) if n != o)
            output = sorted(shifted+[marker]+[a-v for v in receivers])
            inp = sorted(old+[-d]+[a]*(k-g))
            assert sum(output) == sum(inp)+g*a
            marks, lows = rank_values(a, output)
            record = (d, marks.index(marker), tuple(lows.index(v) for v in receivers))
            assert decode(a, output, ends, g, record) == (inp, marker, jumps)
            cases += 1
    return cases


def exhaustive():
    # Small scaled intervals. Include negative deficits and split one
    # repeated excess class as in the main argument.
    cases = 0
    for g in range(1, 5):
        for H in range(4*g+1, 4*g+9):
            a = 32*H+1
            reg = regions(a, H)
            choices = [(lo, (lo+hi-g)//2, hi-g) for lo, hi in reg]
            for ends in product(*choices):
                for d in range(-g, a+1):
                    if ends[-1] <= d < ends[-1]+g:
                        continue
                    u = move(d, ends, g)
                    assert u >= max(d, 0) and undo(u, ends, g) == d
                    if d != u:
                        assert 4*u < a and (u < 3*H//4 or 2*u >= 3*H)
                    cases += 1
    return cases


def main():
    print("individual deficit inversions =", exhaustive())
    rng = Random(17126)
    counts = Counter()
    for i in range(400):
        H = 2500+rng.randrange(1500)
        a = rng.randrange(10**6, 10**7)
        k = i % 9 + 1
        g = rng.randint(1, k)
        counts[k] += trial(rng, a, H, g, k)
    assert min(counts.values()) > 10
    print("complete profile decodings by receiver count =", sorted(counts.items()))
    print("total decoded =", sum(counts.values()))


if __name__ == "__main__":
    main()
