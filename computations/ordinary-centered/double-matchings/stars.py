"""Construct the three kinds of output triples and check forced choices."""
from collections import Counter
from itertools import chain, combinations, product


def sample(T, internal, small, large, case):
    m = len(internal)
    t = T+m
    k = T+t
    X = set(range(t))
    u = -1
    Y = X | {u}
    s, q = len(small), len(large)
    p = s+q
    hubs = list(range(t, t+p))
    size = dict(zip(hubs, small+large))
    ell = 2*T-sum(size.values())
    I = list(range(t+p, t+p+ell))
    Z = list(range(t+p+ell, t+p+ell+k))
    L = min(ell, T-3-s)
    assert ell >= 0 and L >= 0
    old = Counter({i: 2 for i in X})
    old.update(size)
    old.update(I)
    assert sum(old.values()) == 2*k
    occupied = set(chain(*internal))
    available = sorted(X-occupied, reverse=True)
    A = [(x, y, available.pop()) for x, y in internal]
    pairs = []
    doubles = []
    spare = []
    for child in sorted(occupied)+[u]*3:
        x, y = available.pop(), available.pop()
        doubles.append(len(pairs))
        pairs.extend([(x, y), (x, y), (x, child)])
    if len(available) % 2:
        x, y, z = available.pop(), available.pop(), available.pop()
        doubles.append(len(pairs))
        pairs.extend([(x, y), (x, y), (x, z)])
    while available:
        x, y = available.pop(), available.pop()
        doubles.append(len(pairs))
        spare.append(len(pairs))
        pairs.extend([(x, y), (x, y)])
    assert len(pairs) == T+3
    counts = Counter(chain.from_iterable(A+pairs))
    cx = [x for x in sorted(X) for _ in range(3-counts[x])]
    assert counts[u] == 3 and len(cx) == T-3
    remaining = list(chain.from_iterable([[h]*size[h] for h in hubs]))+I[L:]
    b = [None]*len(pairs)
    cp = []
    marked = I[:L]
    guards = {}
    for i, h in enumerate(hubs*3):
        ix = spare.pop()
        guards[ix] = h
        remaining.remove(h)
        if case == 3:
            b[ix] = h
        else:
            b[ix] = marked[i]
            cp.append((marked[i], h))
    new = Z[:T-3-s-L]

    def large_entry():
        target = next(x for x in remaining if x in hubs[s:])
        remaining.remove(target)
        return target

    for h in hubs[:s]:
        cp.append((h, large_entry() if q else remaining.pop()))
    for j in new:
        cp.append((j, large_entry()))
    for leaf in marked[(0 if case == 3 else 3*p):]:
        cp.append((leaf, remaining.pop()))
    remaining.extend(i for i in marked if i not in b)
    B = [(x, y, c if c is not None else remaining.pop())
         for (x, y), c in zip(pairs, b)]
    C = [(x, v, w) for x, (v, w) in zip(cx, cp)]
    assert not remaining and len(cp) == len(C) == len(cx)
    triples = A+B+C
    assert all(len(set(tup)) == 3 for tup in triples)
    marks = X | set(hubs[:s]+marked+new)
    deg = Counter(chain(*triples))
    assert deg == old+Counter(marks)+Counter({u: 3})
    assert len(triples) == k and len(marks) == k-3
    assert all(deg[x] == 3 for x in Y)
    assert all(deg[x] >= 4 for x in hubs)
    forced = Counter(tup[i] for tup in A for i in range(3))
    forced.update(x for i in guards for x in pairs[i])
    assert max(forced.values(), default=0) <= 2
    for ix, h in guards.items():
        x, y, c = B[ix]
        assert x in X and y in X
        assert c == h or (c, h) in cp
    # For each receiver count the minimum edges with two degree-two ends.
    for h in hubs:
        frozen = A+[pairs[i] for i in guards if guards[i] == h]
        assert len(frozen) > m+2
        assert all(sum(v not in e for e in frozen) > m for v in Y)
    # Other receivers have full p and m, and every B drops in Y.
    for r in Y-{u}:
        arms = 0
        for i in doubles:
            x, y = pairs[i]
            if (r not in (x, y) and i+2 < len(pairs)
                    and pairs[i+2] == (x, u)):
                arms += 1
        assert arms >= 2
    # At receiver u enumerate every choice on the pairs up to their
    # independent two orders, computing the signed coefficient directly.
    taken = set()
    signed = 1
    residual = Counter()
    for i in doubles:
        (x, y, c), (_, _, d) = B[i:i+2]
        assert x not in taken and y not in taken
        taken.update([x, y])
        orders = Counter()
        for j, l in [(0, 1), (1, 0)]:
            left, right = B[i][1-j], B[i+1][1-l]
            orders[tuple(sorted((left, right)))] += (-1)**(j+l)
        assert orders == Counter({tuple(sorted((x, y))): -2})
        signed *= sum(orders.values())
        residual.update([x, y, c, d])
        if i+2 < len(B) and B[i+2][0] == x:
            _, v, f = B[i+2]
            assert v not in taken
            if v != u:
                taken.add(v)
            residual.update([x, f])
    for x, y, w in A:
        assert x in taken and y in taken and w not in taken
        taken.add(w)
        residual.update([x, y])
    for x, c, d in C:
        assert x in taken and c not in taken
        taken.add(c)
        residual.update([x, d])
    assert taken == marks and residual == old
    assert abs(signed) == 2**len(doubles)
    # For any alternate choices on C away from marked leaves, test the
    # strict increase in the relevant extremal statistic.
    opts = [(v, w) for _, v, w in C if v not in marked]
    for i in range(1, 1+min(len(opts), q or s)):
        for changes in combinations(opts, i):
            if len(set(w for v, w in changes)) != i:
                continue
            after = old.copy()
            for v, w in changes:
                after[v] += 1
                after[w] -= 1
            low = sum(v == 1 for v in after.values())
            small_after = sum(after[h] for h in hubs[:s])
            assert ((case == 3 and low > ell) or small_after > sum(small))
    a = 4*k
    D = a+1-k
    donors = sorted(D+old[i] for i in range(a) if i not in marks)
    assert len(donors) == D+2
    assert all(d > i for i, d in enumerate(donors[:-1]))
    assert (donors[-1] == D+1) == (case == 2)
    if case == 2:
        assert 1 <= L < len(I) and a-len(old) < D+1
    return k, len(doubles)


if __name__ == "__main__":
    samples = Counter()
    orders = set()
    for T, A in product([64, 65, 72, 73], [
            [], [(0, 1)], [(0, 1), (0, 1)], [(0, 1), (1, 2)],
            [(0, 1), (1, 2), (2, 0)], [(0, 1), (2, 3), (3, 4), (4, 5)]]):
        for small in [[], [3], [4, 3]]:
            for case, large in [(1, [13]), (1, [11, 12]), (2, []),
                                (3, [T-4, T+4-sum(small)]),
                                (3, [T-6, T+1-sum(small)])]:
                k, pairs = sample(T, A, small, large, case)
                samples[case, k % 2] += 1
                orders.add(k)
    for (c, odd), count in sorted(samples.items()):
        print("case", c, "order parity", odd, "checked", count)
    print("orders", sorted(orders))
