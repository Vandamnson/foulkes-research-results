"""Check the possible choices for the active labels of all six-label pivots."""
from collections import Counter
from itertools import product
from pathlib import Path


def active():
    for s in Path("slots.txt").read_text().splitlines():
        if not s.startswith("pivot "):
            continue
        triples = [tuple(map(int, t)) for t in s.split()[2:]]
        if len(triples) == 6:
            yield triples


def selections(r, triples):
    state = {0: 1}
    for t in triples:
        if r in t:
            continue
        nxt = Counter()
        for mask, n in state.items():
            for i in t:
                if not mask >> i & 1:
                    nxt[mask | 1 << i] += n
        state = nxt
    return state


def check():
    # 0..5 in block A, 6..11 for the pairs, 12..14 extra,
    # 15 receiver u, 16 any other receiver.
    c, u = 0, 15
    extra = [12, 13, 14]
    more = []
    for j in range(3):
        x, y = 6+2*j, 7+2*j
        more.extend([(c, x, y), (c, x, y), (c, x, u), (c, y, extra[j])])
    examples = 0
    exceptions = 0
    for triples in active():
        assert Counter(i for t in triples for i in t) == {i: 3 for i in range(6)}
        initial = selections(u, triples)
        assert set(initial) == {(1 << 6)-1}
        for r in range(17):
            all_masks = selections(r, triples+more)
            if r < 6:
                for mask in selections(r, triples):
                    deg = sorted(3-(mask >> j & 1) for j in range(6) if j != r)
                    assert deg == [2, 2, 2, 3, 3]
                    exceptions += 1
            elif r == u:
                assert all_masks == {(1 << u)-1: 8*initial[(1 << 6)-1]}
            else:
                assert not all_masks
            examples += 1
    print("pivot and receiver tests", examples)
    print("internal block masks at receivers in A", exceptions)
    assert examples == 255 and exceptions
    for d in range(1, 40):
        for k in range(18, 32):
            S = k-6
            a = k+d-1
            b = a+1
            assert a-S == d+5
            assert a-S-3 == d+2
            assert ((k+d+1) % 2 == 0) == (b % 2 == 1)
            for l in range(k % 2, d+1, 2):
                assert (d-l) % 2 == b % 2
    print("transfer and parity parameter pairs", 39*14)
    count = 0
    for m in range(1, 7):
        for cycles in product([2, 4, 6, 8], repeat=m):
            verts = 1+sum(n-1 for n in cycles)
            assert sum(cycles)-verts == m-1 <= 5
            count += 1
    print("cycle length lists", count)


if __name__ == "__main__":
    check()
