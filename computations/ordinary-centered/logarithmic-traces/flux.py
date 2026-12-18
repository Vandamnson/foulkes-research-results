"""Exact transport feasibility on the interlacing graph. Python 3.10+."""
from collections import defaultdict, deque
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'balanced-flags'))
from check import pts, info, dim, branch

assert __debug__


def transport(out, incoming):
    """Bipartite max flow using integer capacities and augmenting paths."""
    target = sum(out.values())
    assert target == sum(incoming.values())
    if not target:
        return 0
    capacity = defaultdict(dict)
    start, end = -1, -2

    def link(i, j, cap):
        if cap:
            capacity[i][j] = cap
            capacity[j][i] = 0

    edges = 0
    for y, a in out.items():
        link(start,y,a)
        if a:
            for i in range(len(y)):
                z = y[:i]+(y[i]-1,)+y[i+1:]
                if incoming.get(z,0):
                    link(y,z,target)
                    edges += 1
    for z, b in incoming.items():
        link(z,end,b)
    sent = 0
    while sent < target:
        parent = {start:None}
        q = deque([start])
        while q and end not in parent:
            x = q.popleft()
            for y, a in capacity[x].items():
                if a and y not in parent:
                    parent[y] = x
                    q.append(y)
        assert end in parent
        u = end
        path = []
        while u != start:
            path.append((parent[u],u))
            u = parent[u]
        f = min(capacity[i][k] for i,k in path)
        for i,k in path:
            capacity[i][k] -= f
            capacity[k][i] += f
        sent += f
    return edges


def main():
    rows = levels = edges = nodes = 0
    for j in range(3,9):
        for d in range(1, min(6,20//j)+1):
            for x in pts(j*d,j*d,j):
                rows += 1
                v = info(x)[3]
                outgoing = defaultdict(dict)
                incoming = defaultdict(dict)
                for y in branch(x):
                    t = (j-1)*d - sum(y)
                    cross = (j*j-1)*v-j*(j-2)*info(y)[3]-Q(j*t*t,j-1)
                    a,b = (cross-j*t)/2, (cross+j*t)/2
                    assert a >= 0 and b >= 0 and a.denominator == b.denominator == 1
                    outgoing[t][y] = dim(y)*int(a)
                    incoming[t][y] = dim(y)*int(b)
                    nodes += 1
                lo, hi = min(outgoing), max(outgoing)
                assert sum(outgoing[hi].values()) == sum(incoming[lo].values()) == 0
                for t in range(lo,hi):
                    levels += 1
                    edges += transport(outgoing[t], incoming[t+1])
    print('Exact interlacing flow on', rows, 'labels,', nodes, 'children,',
          levels, 'level pairs,', edges, 'active edges')


if __name__ == '__main__':
    main()

