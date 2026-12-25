"""Rank of alternating-slot extraction on small symmetric/exterior powers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod


def inv(seq):
    return sum(x > y for i, x in enumerate(seq) for y in seq[i+1:])


def choose(word, k):
    for a in combinations(word, k):
        b = tuple(i for i in word if i not in a)
        yield a, b, (-1)**inv(a+b)


def transfer(word, i, k, q):
    out = Counter()
    for idx in combinations(range(len(word)), q):
        other = tuple(j for j in range(len(word)) if j not in idx)
        for pieces in product(*(choose(word[j], k) for j in idx)):
            chosen = tuple(v for a, b, s in pieces for v in a)
            keep = tuple(b for a, b, s in pieces)
            if len(set(chosen)) < len(chosen):
                continue
            if (i-k) % 2 and len(set(keep)) < q:
                continue
            rest = tuple(word[j] for j in other)
            sign = (-1)**(i*(inv(idx+other)+inv(rest))+inv(chosen)+(i-k)*inv(keep))
            key = (tuple(sorted(chosen)), tuple(sorted(keep)), tuple(sorted(rest)))
            out[key] += sign*prod(s for a, b, s in pieces)
    return {m: c for m, c in out.items() if c}


def rank(columns):
    pivots = {}
    for col in columns:
        v = {k: Q(c) for k, c in col.items()}
        while v:
            m = min(v)
            if m not in pivots:
                pivots[m] = {b: c/v[m] for b, c in v.items()}
                break
            z = v[m]
            for b, c in pivots[m].items():
                v[b] = v.get(b, 0)-z*c
                if not v[b]:
                    del v[b]
    return len(pivots)


def part_weights(words, d, images=None):
    groups = {}
    for j, word in enumerate(words):
        mult = Counter(v for site in word for v in site)
        groups.setdefault(tuple(mult[i] for i in range(d)), []).append(j)
    counts = Counter({wt: len(group) if images is None else rank(images[j] for j in group)
                      for wt, group in groups.items()})
    ans = {}
    for w in counts:
        if w != tuple(sorted(w, reverse=True)):
            continue
        m = sum((-1)**inv(pi)*counts[tuple(x+pi[j]-j for j, x in enumerate(w))]
                for pi in permutations(range(d)))
        assert m >= 0
        if m:
            dim = prod(Q(w[i]-w[j]+j-i, j-i) for i, j in combinations(range(d), 2))
            assert dim.denominator == 1
            ans[w] = int(dim)*m
    assert sum(ans.values()) == sum(counts.values())
    return ans


def test(d, i, n, k, q):
    alphabet = list(combinations(range(d), i))
    slots = combinations if i % 2 else combinations_with_replacement
    words = list(slots(alphabet, n))
    # If the column has this length, at least q sites supply k slots each.
    length = (q-1)*i+(n-q+1)*(k-1)+1
    types = part_weights(words, d)
    need = sum(x for w, x in types.items() if sum(t > 0 for t in w) >= length)
    images = []
    for word in words:
        value = transfer(word, i, k, q)
        if n > 1:
            alt = transfer((word[1], word[0])+word[2:], i, k, q)
            assert value == {a: (-1)**i*v for a, v in alt.items()}
        images.append(value)
    image_types = part_weights(words, d, images)
    assert all(image_types.get(w, 0) == x for w, x in types.items()
               if sum(t > 0 for t in w) >= length)
    number = rank(images)
    assert sum(image_types.values()) == number
    assert number >= need > 0, (d, i, n, k, q, types, number, need)
    print("d i n k q", d, i, n, k, q, "input", len(words),
          "threshold", length, "required", need, "rank", number)


if __name__ == "__main__":
    for case in [(6, 1, 5, 1, 3), (4, 2, 3, 1, 2), (6, 2, 3, 2, 2),
                 (6, 2, 3, 1, 3), (6, 3, 2, 1, 2), (6, 3, 2, 2, 2),
                 (6, 3, 2, 3, 2), (6, 4, 2, 1, 2)]:
        test(*case)
