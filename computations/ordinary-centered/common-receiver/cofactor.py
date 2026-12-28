"""Check the cofactor directions and extraction on exact symbols."""
from itertools import combinations
from random import Random
from determinants import det, sign


def exercise(n, inside, h, R):
    m = n-2
    cols = [tuple(R.randrange(-5, 6) for _ in range(m)) for _ in range(n)]
    def complementary(i, j):
        tail = tuple(z for z in range(n) if z not in (i, j))
        return sign((i, j)+tail)*det([cols[z] for z in tail])

    rows = []
    for i in range(inside):
        p = inside+2*i
        q = p+1
        tail = [cols[z] for z in range(n) if z not in (i, p, q)]
        orient = sign((p, q, i)+tuple(z for z in range(n) if z not in (i, p, q)))
        x = [orient*det([cols[j]]+tail) for j in range(inside)]
        assert all(c == (complementary(p, q) if j == i else 0)
                   for j, c in enumerate(x))
        rows.append(x)

    subsets = list(combinations(range(inside), h))
    weights = {s: R.randrange(-50, 51) for s in subsets}
    for s in subsets:
        # Inclusion-exclusion extracts the coefficient of the squarefree
        # product of the h selected directions in a homogeneous form of degree h.
        value = 0
        for r in range(h+1):
            for take in combinations(s, r):
                proj = [sum(rows[i][j] for i in take) for j in range(inside)]
                for b, c in weights.items():
                    term = c
                    for j in b:
                        term *= proj[j]
                    value += (-1)**(h-r)*term
        expected = weights[s]
        for j in s:
            expected *= complementary(inside+2*j, inside+2*j+1)
        assert value == expected
    return len(subsets)


if __name__ == "__main__":
    R = Random(7419)
    for inside in [2, 3, 4]:
        total = sum(exercise(3*inside, inside, h, R)
                    for h in range(1, inside+1) for _ in range(2))
        print("slots", 3*inside, "donor subsets", total)
