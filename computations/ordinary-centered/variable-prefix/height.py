"""Test the partial sum inequality of Corollary 5, with scaled occupations."""
from collections import Counter
from itertools import combinations_with_replacement
from balance import dot, points
from faces import weight
assert __debug__


def check():
    stats = Counter()
    for cap in (8, 11, 14):
        for tail in combinations_with_replacement((2, 3, 5, 7, cap), 4):
            p = (1,)+tail
            sites = points(p, cap)
            for mode in range(3):
                occ = [weight(p, v, cap, mode) for v in sites]
                # Scale budgets, allowed box counts, mass and slacks by four.
                C = sum(occ)
                B = sum(v[0]*w for v, w in zip(sites, occ))
                assert 2*B <= cap*C
                for t in (2, 3, 4):
                    rows = sorted((sum(v[i]*w for v, w in zip(sites, occ))
                                   for i in range(t, len(p))), reverse=True)
                    total = sum(x*x for x in rows)
                    assert cap*4*sum(rows) <= 4*(cap*C-2*B)+total
                    for L in (1, C//3, C-1, C, 2*C):
                        boxes = [x for x in rows for _ in range(x)]
                        h = boxes[L-1] if 0 < L <= len(boxes) else 0
                        partial = sum(boxes[:L])
                        assert partial == h*L+sum(x*max(0, x-h) for x in rows)
                        assert partial <= min(L*rows[0], total)
                        left = (4*cap-h)*(8*B-total)
                        right = 4*cap*(8*B-partial-h*(C-L))
                        assert left >= right
                        stats["cut inequalities"] += 1
                        stats["strict truncation"] += partial < total
                        stats["partial row"] += h > 0 and L < len(boxes) and boxes[L] == h
                        if L >= C and partial < 8*B:
                            assert h < 4*cap and total < 8*B
                            stats["positive full margin"] += 1
                            stats["first row bound inconclusive"] += L*rows[0] >= 8*B
    for key, value in sorted(stats.items()):
        print(key, value)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    check()
