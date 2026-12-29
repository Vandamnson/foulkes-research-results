"""Independent monomial power membership for Section 7."""
from functools import lru_cache
from itertools import combinations, product


@lru_cache(None)
def contains(blocks, r, a):
    if not a:
        return True
    for rows in combinations(range(len(blocks)), r):
        if all(blocks[i] for i in rows):
            rest = tuple(sorted(x-int(i in rows) for i, x in enumerate(blocks)))
            if contains(rest, r, a-1):
                return True
    return False


def test():
    checks = positive = 0
    for r, a, e in product(range(2, 6), range(1, 5), range(2, 6)):
        p = r-1
        for old in product((0, e+1), repeat=p):
            for fresh in product(range(e+2), repeat=3):
                # The e single-use extra labels have no complete block.
                degrees = tuple(e*a+x for x in old)+(e*(a-1),)+fresh
                blocks = tuple(sorted(x//e for x in degrees))
                vanishes = contains(blocks, r, a)
                checks += 1
                positive += vanishes
                assert vanishes == (max(fresh) >= e)
    print("tested products", checks, "members", positive, "survivors", checks-positive)


if __name__ == "__main__":
    test()
