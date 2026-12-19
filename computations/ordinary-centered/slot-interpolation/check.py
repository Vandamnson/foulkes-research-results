"""Exact diagnostics for interpolation on permutation orbits. Python 3.10+."""
from collections import Counter, deque
from functools import lru_cache
from itertools import accumulate, combinations, permutations
from math import comb, factorial, prod
from random import Random


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


@lru_cache(None)
def weak(t, length):
    if length == 1:
        return [(t,)]
    return [(i,) + v for i in range(t+1) for v in weak(t-i, length-1)]


def pleth(a, b, lam):
    """Truncated weight character followed by the Weyl alternant."""
    length = len(lam)
    cols = [(tuple(lam[i]-i+p[i] for i in range(length)), sign(p))
            for p in permutations(range(length))]
    limits = tuple(lam[i]-i+length-1 for i in range(length))
    wt = [{} for _ in range(a+1)]
    wt[0][(0,)*length] = 1
    for v in weak(b, length):
        for level in range(1, a+1):
            for u, count in wt[level-1].items():
                y = tuple(i+j for i, j in zip(v, u))
                if all(i <= j for i, j in zip(y, limits)):
                    wt[level][y] = wt[level].get(y, 0) + count
    return sum(s * wt[a].get(y, 0) for y, s in cols)


B = tuple(range(6))
ROWS = ('456', '34', '25', '136', '14', '16')
TEST = ('4', '6', '5', '35', '246', '1245', '1345', '1236', '1236')
FACTORS = [tuple(int(i)-1 for i in word) for word in TEST]


def det(X, I):
    return sum(sign(p)*prod(X[x][I[y]] for x, y in enumerate(p))
               for p in permutations(range(len(I))))


def minors(X, sizes):
    return {I: det(X, I) for h in set(sizes) for I in combinations(B, h)}


def act(M, t, p):
    J = [p[i] for i in t]
    return sign(J)*M[tuple(sorted(J))]


def surviving(X, factors):
    M = minors(X, map(len, factors))
    return {p: v for p in permutations(B)
            if (v := prod(act(M, t, p) for t in factors))}


def sparse():
    assert [sum(i in t for t in FACTORS) for i in B] == [4]*6
    Q = [[(2 + i*7 + j*j) if str(j+1) in ROWS[i] else 0 for j in B] for i in B]
    detQ = det(Q, B)
    assert detQ
    hits = surviving(Q, FACTORS)
    assert list(hits) == [B]
    # Reverse the rows of the cofactor matrix to clear the denominator.
    dual = [[(-1)**(i+j)*det([Q[s] for s in B if s != i],
                              [t for t in B if t != j]) for j in B]
            for i in reversed(B)]
    complements = [tuple(i for i in B if i not in t) for t in FACTORS]
    dual_hits = surviving(dual, complements)
    assert list(dual_hits) == [B]
    assert abs(dual_hits[B]) == abs(hits[B]*detQ**sum(len(t)-1 for t in complements))
    print("Sparse and complementary survivors", len(hits), len(dual_hits),
          "of", factorial(6), "det Q", detQ, "P(Q)", hits[B])


def tabs():
    # Read the rows of a standard tableau of shape (3,2,1). Return its columns.
    for i,j,k,l,m,n in permutations(B):
        if i < j < k and l < m and i < l < n and j < m:
            yield ((i,l,n), (j,m), (k,))


def bareiss(A):
    """Integral determinant, with row exchanges."""
    w = [row.copy() for row in A]
    parity = previous = 1
    for c in range(len(A)-1):
        pivot = next((j for j in range(c, len(A)) if w[j][c]), None)
        if pivot is None:
            return 0
        if pivot != c:
            w[c], w[pivot] = w[pivot], w[c]
            parity = -parity
        for i in range(c+1, len(A)):
            for j in range(c+1, len(A)):
                w[i][j], rem = divmod(w[c][c]*w[i][j]-w[i][c]*w[c][j], previous)
                assert rem == 0
        previous = w[c][c]
    return parity*w[-1][-1]


def rank_certificate():
    # No normalization by 6!.  Fill 16 successive 4-by-6 matrices row by row.
    vals = []
    x = 1
    for _ in range(16*4*6):
        x = (16807*x) % 2147483647
        vals.append(x % 101)
    it = iter(vals)
    A = []
    for _ in range(16):
        M = minors([[next(it) for j in B] for i in range(4)], range(1,5))
        weights = {p: prod(act(M, t, p) for t in FACTORS) for p in permutations(B)}
        A.append([sum(w*prod(act(M, t, p) for t in F) for p,w in weights.items())
                  for F in tabs()])
    assert all(len(row) == 16 for row in A)
    determinant = bareiss(A)
    assert determinant % 1000003 == 133189
    print("Unnormalized evaluation rank", len(A), "determinant mod 1000003",
          determinant % 1000003)
    shape = (12,8,6,4)
    mult = pleth(5,6,shape), pleth(6,5,shape)
    assert mult == (10,23)
    print("Independent plethysm calculation", shape, mult)


def complete(reserved, sizes, demands):
    """Unit-capacity test-slot edges. Return the completed column masks."""
    n, b = len(sizes), len(demands)
    source, sink = n+b, n+b+1
    graph = [[] for _ in range(sink+1)]

    def edge(u, v, cap):
        assert cap >= 0
        graph[u].append([v,len(graph[v]),cap])
        graph[v].append([u,len(graph[u])-1,0])

    for i, mask in enumerate(reserved):
        edge(source, i, sizes[i]-mask.bit_count())
        for j in range(b):
            if not ((mask >> j) & 1):
                edge(i, n+j, 1)
    for j, x in enumerate(demands):
        edge(n+j, sink, x)

    def augment(u, bound):
        if u == sink:
            return bound
        while ptr[u] < len(graph[u]):
            e = graph[u][ptr[u]]
            v, rev, cap = e
            if cap and dist[v] == dist[u]+1:
                pushed = augment(v, min(bound, cap))
                if pushed:
                    e[2] -= pushed
                    graph[v][rev][2] += pushed
                    return pushed
            ptr[u] += 1
        return 0

    while True:
        dist = [-1]*len(graph)
        dist[source] = 0
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v, rev, cap in graph[u]:
                if cap and dist[v] < 0:
                    dist[v] = dist[u]+1
                    queue.append(v)
        if dist[sink] < 0:
            break
        ptr = [0]*len(graph)
        while augment(source, b):
            pass
    out = reserved.copy()
    for i in range(n):
        for v, rev, cap in graph[i]:
            if n <= v < n+b and cap == 0:
                out[i] |= 1 << (v-n)
        assert out[i].bit_count() == sizes[i]
    return out


def incidence():
    tree = [(0,1),(0,2),(2,3),(0,4),(4,5),(5,6)]
    triples = [(1,3,6),(0,1,5),(0,2,6),(3,4,5),(2,4,5),(0,1,3),
               (0,1,6),(2,3,4),(2,5,6),(2,3,6),(3,4,6),(1,4,5)]
    edges = tree + triples
    b = len(edges)
    rows = [sum(1 << j for j,e in enumerate(edges) if i in e) for i in range(7)]
    assert sorted(x.bit_count() for x in rows) == [6]+[7]*6
    assert len(set(edges)) == b
    assert all(x & y != x for x in rows for y in rows if x != y)
    assert sum({tuple(sorted((p[i],p[j]))) for i,j in tree} == set(tree)
               for p in permutations(range(7))) == 1
    # Count systems with given representative set, including multiplicities.
    systems = Counter({0: 1})
    for row in rows:
        nxt = Counter()
        for mask, count in systems.items():
            for j in range(b):
                if ((row & ~mask) >> j) & 1:
                    nxt[mask | (1 << j)] += count
        systems = nxt
    pool = list(systems)
    cumulative = list(accumulate(systems.values()))
    rng = Random(198)

    def draw(m):
        mask, = rng.choices(pool, cum_weights=cumulative)
        extra = [i for i in range(b) if not (mask >> i) & 1]
        return mask | sum(1 << i for i in rng.sample(extra,m-7))

    def counts(masks):
        return [sum((m >> i) & 1 for m in masks) for i in range(b)]

    tests = [draw(7+j%3) for j in range(4500)]
    # Bit j records that test j avoids the slot in question.
    excluded = [sum(1 << j for j,m in enumerate(tests) if not (m >> i) & 1)
                for i in range(b)]
    minimal = []
    checked = 0
    for size in range(1,8):
        for t in combinations(range(b),size):
            checked += 1
            missing = (1 << len(tests))-1
            for i in t:
                missing &= excluded[i]
                if not missing:
                    break
            if missing:
                continue
            mask = sum(1 << i for i in t)
            if not any((mask & row) == row for row in minimal):
                minimal.append(mask)
    assert set(minimal) == set(rows)
    print("Systems and representative sets", cumulative[-1], len(pool))
    print("Hitting-set search: tests, nonempty subsets, minimal supports",
          len(tests), checked, len(minimal))

    # Padding with one or two additional slots per test.
    sizes = [8+j%2 for j in range(5401)]
    reserved = [draw(7) for _ in sizes]
    total = sum(t.bit_count() for t in tests)+sum(sizes)
    target = [total//b+int(i < total%b) for i in range(b)]
    used = counts(tests+reserved)
    demand = [x-y for x,y in zip(target,used)]
    padding = complete(reserved, sizes, demand)
    assert all((m & s)==s and s in systems for m,s in zip(padding,reserved))
    assert counts(tests+padding) == target
    print("Completed tests and slot counts",len(tests+padding),target)


def dimensions():
    # Verify the three estimates used for counting source multiplicities on
    # every admissible partition in three small sizes by exact arithmetic.
    def partitions(n, length, bound):
        if length == 0:
            if n == 0:
                yield ()
            return
        for start in range(min(n,bound), (n+length-1)//length-1, -1):
            for tail in partitions(n-start,length-1,start):
                yield (start,)+tail

    def weyl(lam, n):
        x = lam+(0,)*(n-len(lam))
        pairs = list(combinations(range(n),2))
        numerator = prod(x[i]-x[j]+j-i for i,j in pairs)
        denominator = prod(j-i for i,j in pairs)
        val, rem = divmod(numerator, denominator)
        assert rem == 0
        return val

    cases = 0
    for a,b in [(3,5),(4,7),(5,6)]:
        M = comb(a+b-1,b)
        cauchy = 0
        for lam in partitions(a*b,a,a*b):
            da = weyl(lam,a)
            db = weyl(lam,b)
            N = sum(min(b,w) for w in lam)
            assert da <= (a*b+a)**N
            assert db * b**(a*(b-a)) >= da * prod(b+x for x in lam)**(b-a)
            cauchy += da**2
            cases += 1
        assert cauchy == comb(a*a+a*b-1,a*b)
        assert cauchy <= (a*b+1)**a * M**a
        for size in range(a//2+1):
            for parts in combinations(range(2,a+1,2),size):
                shape = (a*b-sum(parts),)+tuple(reversed(parts))
                assert pleth(a,b,shape) > 0
    print("Weyl comparisons and matrix Cauchy: partitions", cases)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    sparse()
    rank_certificate()
    incidence()
    dimensions()
