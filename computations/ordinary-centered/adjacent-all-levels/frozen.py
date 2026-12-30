"""Restricted tag map on unsymmetrized positive slots and a full singleton group.

The positive slots are treated as different intersection classes, even at
equal omission counts. The singleton slots carry the actual site character.
We test sorted old contents, using permutations of V to cover the others.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from functools import cache
from exterior import rank, wedge

assert __debug__


@cache
def subsets(a, n):
    return tuple(sum(1 << x for x in I) for I in combinations(range(a), n))


def columns(a, w, positive, j):
    # Each positive position is either marked, or an ordinary small site.
    t = len(positive)
    n = a-w-t
    assert n >= 0
    for m in range(max(0, j-n), min(j, t)+1):
        z = j-m
        if a % 2 == 0 and z > 1:
            continue
        for marked in combinations(range(t), m):
            # Marker positions come first for the input. The z plain markers
            # are indistinguishable, so we use their shuffle multiplicity.
            def tails(k, masks, counts):
                if k < t:
                    size = positive[k]+int(k not in marked)
                    for mask in subsets(a, size):
                        yield from tails(k+1, masks+(mask,),
                                         tuple(c+(mask >> i & 1)
                                               for i,c in enumerate(counts)))
                    return
                if n-z == 0:
                    choices = [()]
                elif a % 2:
                    choices = combinations(range(a), n-z)
                else:
                    choices = combinations_with_replacement(range(a), n-z)
                for plain in choices:
                    weight = tuple(c+plain.count(i) for i,c in enumerate(counts))
                    if all(x >= y for x,y in zip(weight, weight[1:])):
                        yield weight, (marked, masks, z, plain)
            yield from tails(0, (), (0,)*a)


def sign(items):
    return (-1)**sum(x > y for i,x in enumerate(items) for y in items[i+1:])


def image(a, j, entry):
    marked, masks, z, plain = entry
    out = Counter()
    for I in combinations(range(a),j):
        for tags in permutations(I):
            if list(tags[:z]) != sorted(tags[:z]):
                continue  # the omitted permutations have the same sign twice
            now = tags[:z]+plain
            v = sign(tags)
            if a % 2:
                if len(set(now)) < len(now):
                    continue
                v *= sign(now)
            sites = list(masks)
            for k,x in zip(marked,tags[z:]):
                sites[k], s = wedge(sites[k], x)
                v *= s
            if v:
                out[I, tuple(sorted(now)), tuple(sites)] += v
    return out


def test(a, w, positive):
    f = sum(positive)
    t = len(positive)
    stats = [0]*5
    for j in range(1,min(4,a-w)+1):
        guaranteed = (j+w > f) if a % 2 else (t+f+1 <= a)
        groups = {}
        for wt, entry in columns(a,w,positive,j):
            groups.setdefault(wt,[]).append(entry)
        for entries in groups.values():
            r = rank(image(a,j,e) for e in entries)
            k = len(entries)-r
            if guaranteed:
                assert k == 0, (a,w,positive,j,k)
                stats[0] += 1
                stats[1] += r
            else:
                stats[2] += 1
                stats[3] += len(entries)
                stats[4] += k
    print(a, w, positive, *stats, flush=True)
    return stats


print("a w positive-omissions covered-blocks covered-columns outside-blocks outside-columns outside-null")
cases = [(a,w,p) for a in range(3,7) for p in ((1,),(2,),(1,1),(1,2),(1,1,1))
         for w in range(0,min(a-len(p),2)+1)]
rows = [test(*args) for args in cases]
print("totals", *map(sum, zip(*rows)))
