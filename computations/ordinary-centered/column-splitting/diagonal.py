"""Count the block projections in Lemma 3 by exact characters and subset counts."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import comb, prod, factorial as fac
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"alternating-columns"))
from alternating import partitions, char, dim
assert __debug__


@cache
def cycles(m):
    return tuple((pi, (-1)**(m-len(pi))*(fac(m)//prod(k**n*fac(n)
                  for k, n in Counter(pi).items()))) for pi in partitions(m, m))


@cache
def trace(sh, pi):
    return char(sh, pi+(1,)*(sum(sh)-sum(pi)))


@cache
def sign(s, group):
    total = sum(count*prod(trace(sh, pi) for sh in group) for pi, count in cycles(s))
    n, rem = divmod(total, fac(s))
    assert rem == 0 and n >= 0
    return n


@cache
def overlap(v, sizes):
    out = Counter({v: 1})
    for u in sizes:
        temp = Counter()
        for m, count in out.items():
            for d in range(max(0, u-v+m), min(m, u)+1):
                temp[m-d] += count*comb(m, d)*comb(v-m, u-d)
        out = temp
    assert sum(out.values()) == prod(comb(v, u) for u in sizes)
    return out


def check(v, p, H, J):
    total = positive = forced = strict = split = tight = 0
    for group in combinations_with_replacement(partitions(v, H), p):
        tops = tuple(s[:J] for s in group)
        lows = tuple(s[J:] for s in group)
        sizes = tuple(sum(s) for s in lows)
        if 2*sum(sizes) >= v:
            continue
        exact = sign(v, group)
        upper = prod(map(dim, lows))*sum(
            count*sign(m, tops) for m, count in overlap(v, sizes).items())
        assert exact <= upper, (v, group, exact, upper)
        for a, b, c in zip(tops, lows, group):
            assert dim(a)*dim(b) <= dim(c) <= comb(v, sum(b))*dim(a)*dim(b)
        total += 1
        positive += exact > 0
        forced += upper == 0
        strict += upper < prod(map(dim, group))
        split += sum(sizes) > 0
        tight += upper == exact
    print("v p height cutoff", v, p, H, J, "tuples", total, "positive", positive,
          "forced zero", forced, "strict", strict, "nonempty split", split, "tight", tight)


if __name__ == "__main__":
    for v in range(4, 13):
        check(v, 3, 3, 2)
    check(9, 4, 3, 2)
    check(10, 3, 4, 2)
    check(10, 3, 3, 1)
    check(11, 2, 4, 3)
