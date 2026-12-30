"""Check the ordering used in Sections 6 and 7, including parallel edges."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from random import Random


def order_edges(edges):
    adj = defaultdict(list)
    for i, (a, b) in enumerate(edges):
        assert a != b
        adj[a].append(i)
        adj[b].append(i)
    seen = set()
    used = set()
    phases = [[], []]
    for root in adj:
        if root in seen:
            continue
        vertices = {root}
        queue = [root]
        cc = []
        for v in queue:
            for i in adj[v]:
                if i in used:
                    continue
                used.add(i)
                cc.append(edges[i])
                for u in edges[i]:
                    if u not in vertices:
                        vertices.add(u)
                        queue.append(u)
        seen.update(vertices)
        phase = int(len(vertices) > len(cc))
        phases[phase].extend(cc)
    return phases[0]+phases[1]


def markers(edges, m, p):
    seq = order_edges(edges)
    first = {}
    degree = Counter(x for e in edges for x in e)
    B = len(seq)
    v = len(degree)
    assert B == len(edges) and v-B >= m+p
    q = 0
    for i, e in enumerate(seq, start=1):
        for a in e:
            if a not in first:
                first[a] = i
                q += degree[a] >= 2
        assert q <= i+1 and len(first)-i <= v-B
    choices = [x for x in first if degree[x] >= 2]
    leaves = [x for x in first if degree[x] == 1]
    choices.extend(leaves[::-1][:B+m+p-len(choices)])
    choices.sort(key=lambda x: first[x])
    assert len(choices) == len(set(choices)) == B+m+p
    when = {x: j//m for j, x in enumerate(choices)}
    # Two full preceding blocks followed by p padding edges.
    for x, i in first.items():
        if x not in when:
            assert degree[x] == 1
        else:
            assert when[x] < (2*m+p+i-1)//m
    return seq, choices


if __name__ == "__main__":
    count = 0
    tested = 0
    for v in range(2, 8):
        pairs = list(combinations(range(v), 2))
        for n in range(1, v):
            for edges in combinations_with_replacement(pairs, n):
                if len({x for e in edges for x in e}) != v:
                    continue
                count += 1
                for m in range(1, v-n+1):
                    p = (-n) % m
                    if v-n >= m+p:
                        markers(edges, m, p)
                        tested += 1
    print("multigraphs on at most 7 vertices with v > edges, no unused vertices",
          count, "block tests", tested)
    rand = Random(56179)
    count = 0
    for m in (4, 6, 10, 12, 16, 22, 28):
        for p in range(m):
            for _ in range(10):
                n = rand.randrange(3, 100)
                edges = [tuple(rand.sample(range(n), 2)) for j in range(2*n)]
                needed = len(edges)+2*m-len({x for e in edges for x in e})
                needed += (-p-len(edges)-needed) % m
                edges.extend((n+2*j, n+2*j+1) for j in range(needed))
                rand.shuffle(edges)
                markers(edges, m, p)
                count += 1
    print("seeded mixed orders and every padding residue", count)
