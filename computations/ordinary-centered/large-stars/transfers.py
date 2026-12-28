"""Donor counts, parity and the possible hit blocks."""
from itertools import combinations, combinations_with_replacement


def counts():
    cases = 0
    for h in range(6):
        for q in range(18, 80):
            l = q-2*h
            assert l >= h+3 and l >= 4
            for cross in range(1+int(h == 0)):
                for blocks in [6, 11, 12, 16, 17, 18, 77]:
                    k = blocks+q+cross
                    for D in [1, 2, 3, 1000]:
                        a = D+k-1
                        z = a-blocks-h-l
                        assert z == D-1+h+cross
                        for change in range(1+int(h+cross > 0)):
                            assert z-(h+cross-change) == D-1+change
                            donors = [D]*(D-1)+[D+1]*2
                            last = D+1-change
                            assert all(d > i for i, d in enumerate(donors))
                            assert len(donors) == D+1
                            assert len(donors)+1 == D+2
                            assert len(donors)-last == change
                            assert (k % 2 == (D+1) % 2) == ((a+1) % 2 == 1)
                            cases += 1
    return cases


def hits(n):
    # Enumerate all unordered triples of a regular multihypergraph,
    # then all possible mark sets at each receiver in its own block.
    count = 0
    for tri in combinations_with_replacement(combinations(range(n), 3), n):
        if any(sum(i in t for t in tri) != 3 for i in range(n)):
            continue
        for r in range(n):
            used = {frozenset()}
            for t in tri:
                if r not in t:
                    used = {s | {i} for s in used for i in t if i not in s}
            for s in used:
                old = sorted(3-int(i in s) for i in range(n) if i != r)
                assert old == [2]*(n-3)+[3]*2
                count += 1
    return count


if __name__ == "__main__":
    print("transfer parameters", counts())
    for n in [5, 6]:
        print("labels", n, "hit-block masks", hits(n))
