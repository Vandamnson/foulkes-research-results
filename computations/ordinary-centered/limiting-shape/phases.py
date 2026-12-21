"""Test the two phase arguments by exact tree and projection counts."""
from itertools import combinations, product
from random import Random


def trees(r, s):
    edges = [(i, j) for i in range(r) for j in range(r, r+s)]
    visits = dict.fromkeys(edges, 0)
    count = 0
    for choice in combinations(edges, r+s-1):
        colors = list(range(r+s))
        for u, v in choice:
            if colors[u] == colors[v]:
                break
            colors = [colors[u] if x == colors[v] else x for x in colors]
        else:
            assert len(set(colors)) == 1
            count += 1
            for e in choice:
                visits[e] += 1
    assert count == r**(s-1)*s**(r-1)
    assert all(x*r*s == count*(r+s-1) for x in visits.values())
    return count


def projection(points, fixed):
    # All coordinates are on a common integer scale of 65.
    k, m = len(points), len(points)+len(fixed)
    assert all(x*x+y*y == 65**2 for x, y in points+fixed)
    assert sum(x for x, _ in points) == sum(y for _, y in points) == 0
    axis = max(range(2), key=lambda a: sum(p[a]**2 for p in points))
    z = [p[axis] for p in points]
    assert 2*sum(y*y for y in z) >= k*65**2
    assert 8*sum(8*x >= 65 for x in z) >= k
    assert 8*sum(8*x <= -65 for x in z) >= k
    # Positive radial rescalings cannot shrink a projection away from zero.
    z = [x*10000 for x in z]
    z.extend(p[axis]*(10000+i) for i, p in enumerate(fixed))
    scale = 650000
    values = sorted([-scale//10, scale//10]+[x for x in z if 10*abs(x) < scale])
    width = max(y-x for x, y in zip(values, values[1:]))
    assert width*5*(m+1) >= scale
    x = next(x for x, y in zip(values, values[1:]) if y-x == width)
    a = [v for v in z if v <= x]
    b = [v for v in z if v > x]
    assert 8*min(len(a), len(b)) >= k and min(b)-max(a) >= width


if __name__ == "__main__":
    counts = [trees(r, s) for r in range(1, 5) for s in range(r, 6) if r+s <= 8]
    rng = Random(531452)
    unit = [(x, y) for x, y in product(range(-65, 66), repeat=2)
            if x*x+y*y == 65**2]
    spectra = 0
    for i in range(1, 34):
        for j in range(100):
            moved = []
            for _ in range(i):
                x, y = rng.choice(unit)
                moved.extend(((x, y), (-x, -y)))
                if rng.randrange(2):
                    moved.extend(((-y, x), (y, -x)))
            fixed = rng.choices(unit, k=rng.randint(0, 3*i))
            projection(moved, fixed)
            spectra += 1
    print("Bipartite graphs, spanning trees:", len(counts), sum(counts))
    print("Spectra of phased two- and four-cycles with fixed sites:", spectra)
