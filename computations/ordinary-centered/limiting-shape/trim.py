"""Check the trimming argument by exact integer flows between dimension laws."""
from collections import defaultdict, deque
from fractions import Fraction as Fr
from functools import cache
from branch import parts, dimension, children


@cache
def law(a, r):
    # Count ordinary paths all the way to the bottom, grouped at rank r.
    if len(a) == r:
        return {a: dimension(a)}
    counts = defaultdict(int)
    for b in children(a):
        for label, mass in law(b, r).items():
            counts[label] += mass
    assert sum(counts.values()) == dimension(a)
    return dict(counts)


def couple(a, b, t, r):
    U, V = law(a, r), law(b, r)
    source, target = "source", "target"
    residual = defaultdict(dict)
    total = dimension(a)*dimension(b)

    def edge(i, j, capacity):
        residual[i][j] = capacity
        residual[j][i] = 0

    for x, count in U.items():
        edge(source, ("U", x), count*dimension(b))
    for y, count in V.items():
        edge(("V", y), target, count*dimension(a))
    for x in U:
        for y in V:
            # In columns the removed diagram has height at most t.
            if all(v >= z >= e for v, z, e in zip(x, y, x[t:]+(0,)*t)):
                edge(("U", x), ("V", y), total)

    moved = 0
    while moved < total:
        prev = {source: None}
        queue = deque([source])
        while queue and target not in prev:
            i = queue.popleft()
            for j, cap in residual[i].items():
                if cap and j not in prev:
                    prev[j] = i
                    queue.append(j)
        assert target in prev
        path = []
        v = target
        while v != source:
            u = prev[v]
            path.append((u, v))
            v = u
        f = min(residual[i][j] for i, j in path)
        for i, j in path:
            residual[i][j] -= f
            residual[j][i] += f
        moved += f
    left, right = defaultdict(int), defaultdict(int)
    count = sharp = 0
    for y in V:
        for i, f in residual[("V", y)].items():
            if f and i != target:
                x = i[1]
                assert sum(y) >= sum(x)-t*x[0]
                left[x] += f
                right[y] += f
                count += 1
                sharp += sum(y) == sum(x)-t*x[0] and x[0] > 0
    assert left == {x: z*dimension(b) for x, z in U.items()}
    assert right == {y: z*dimension(a) for y, z in V.items()}
    return count, sharp


def moment(a, r, z):
    return sum(v*z**sum(x) for x, v in law(a, r).items())/dimension(a)


def check():
    pairs = edges = tight = moments = strict = 0
    for n in range(3, 7):
        for size in range(1, 11):
            for a in parts(size, n, size):
                for r in range(1, n):
                    for t in range(1, min(3, n-1)+1):
                        if a[t-1] == a[t]:
                            continue
                        b = a[t:]+(0,)*t
                        num, eq = couple(a, b, t, r)
                        edges += num
                        tight += eq
                        pairs += 1
                    if r > 1:
                        for z in (Fr(11, 10), Fr(3, 2), Fr(3)):
                            joint = moment(a, r, z)
                            independent = moment(a, 1, z)**r
                            assert joint <= independent
                            moments += 1
                            strict += joint < independent
    assert tight and strict
    print("Coupled laws, positive pairs, nonzero equality cases:",
          pairs, edges, tight)
    print("Joint exponential inequalities, strict:", moments, strict)


if __name__ == "__main__":
    check()
