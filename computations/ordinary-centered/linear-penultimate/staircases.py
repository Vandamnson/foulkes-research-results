"""Enumerate both clean staircase systems independently of the forcing order."""
from itertools import combinations


def test(g, plus):
    N = g+plus
    U = ["u"+str(i) for i in range(1, g+1)]
    T = ["t"+str(i) for i in range(1, N)]
    rows = [U[:i]+T[i-1:] for i in range(1, g+1)]
    if plus:
        rows.extend([["Y"]+U[1:]+["X"], ["Yp"]+U[1:]+["Y"]])
        equal = [((g, 1), (g+1, 1)), ((g, 2), (g+1, 2)),
                 ((0, 0), (g, 0)), ((1, 0), (g+1, 0))]
    else:
        rows.append(["Y"]+U[1:])
        equal = [((0, 0), (1, 0)), ((g-1, 1), (g, 1)), ((g-1, 0), (g, 0))]
    labels = list(dict.fromkeys(j for row in rows for j in row))
    order = U+[j for j in labels if j not in U]
    cells = [(r, t) for r in range(len(rows)) for t in range(N)]
    owner = {c: rows[c[0]][c[1]] for c in cells}
    var = dict(zip(cells, range(len(cells))))
    for i, j in equal:
        var[j] = var[i]
    positions = {j: [var[c] for c in cells if owner[c] == j] for j in order}
    groups = [[var[i, j] for j in range(N)] for i in range(len(rows))]
    for col in groups:
        assert len(set(col)) == N

    def solutions(hits):
        # Outside receivers have no cells. Rename the hit colors freely.
        fixed = {}
        for color, j in enumerate(hits):
            for v in positions[j]:
                if fixed.setdefault(v, color) != color:
                    return
        diff = groups+[positions[j] for j in order if j not in hits]
        nbr = {v: set() for v in var.values()}
        for group in diff:
            if len(group) > len(set(group)):
                return
            for v in group:
                nbr[v].update(set(group)-{v})
        domains = {v: (1 << N)-1 for v in nbr}
        for v, color in fixed.items():
            domains[v] = 1 << color

        def search(D):
            D = D.copy()
            stack = [v for v in D if D[v].bit_count() == 1]
            while stack:
                v = stack.pop()
                for w in nbr[v]:
                    if D[w] & D[v]:
                        D[w] ^= D[v]
                        if not D[w]:
                            return
                        if D[w].bit_count() == 1:
                            stack.append(w)
            for group in diff:
                pool = 0
                for v in group:
                    pool |= D[v]
                if pool.bit_count() < len(group):
                    return
            sizes = [(s.bit_count(), -len(nbr[v]), v) for v, s in D.items()
                     if s.bit_count() > 1]
            if not sizes:
                yield {j: tuple(D[v].bit_length()-1 for v in positions[j]) for j in order}
                return
            v = min(sizes)[2]
            mask = D[v]
            while mask:
                E = D.copy()
                E[v] = mask & -mask
                mask -= E[v]
                yield from search(E)

        yield from search(domains)

    sets = total = 0
    for k in range(g+1):
        for hits in combinations(order, k):
            sets += 1
            for solution in solutions(hits):
                total += 1
                assert list(hits) == U, (g, plus, hits, solution)
                for j, y in enumerate(T, 1):
                    assert solution[y] == tuple(range(N-j, N)), solution
                assert solution["Y"] == ((0, g) if plus else (0,))
                if plus:
                    assert solution["Yp"] == (0,) and solution["X"] == (g,)
    assert total == 1
    print("g", g, "rank", N, "receiver subsets", sets, "solutions", total)


for g in range(3, 8):
    test(g, 0)
    test(g, 1)
