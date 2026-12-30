"""Check the marking order of Section 8 on large seeded multigraphs."""
from budgets import prime_order, ceil
from random import Random

rand = Random(9856400)
total = nsites = 0
for g in (3, 4, 5, 6, 10, 17, 25, 31, 41, 57):
    M = prime_order(g+1)
    for m in (1, 3, 5, 8, 17, 25, 47):
        for groups in (1, 2, 5, 11, 23):
            # Cover [0,m) and a variable number of outside vertices.
            upper = m+rand.randint(2, groups*M+1)
            edges = [(rand.randrange(m), rand.randrange(m, upper))
                     for _ in range(groups*M)]
            # Use the endpoints of a greedy maximal matching as cover.
            cover = set()
            for i, j in edges:
                if i not in cover and j not in cover:
                    cover.update((i, j))
            assert len(cover) <= 2*m <= M*ceil(2*m, M)
            marked = set(cover)
            when = {x: -2 for x in cover}
            for t in range(groups):
                batch = edges[t*M:(t+1)*M]
                assert all(i in cover or j in cover for i, j in batch)
                fresh = {x for pair in batch for x in pair}-marked
                assert len(fresh) <= M
                for x in fresh:
                    when[x] = t-1
                marked.update(fresh)
            assert all(when[x] < i//M for i, e in enumerate(edges) for x in e)
            assert len(when) == len({x for e in edges for x in e})
            total += 1
            nsites += len(when)
print("multigraphs", total, "supported labels", nsites)
