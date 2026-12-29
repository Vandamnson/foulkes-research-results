"""Expand the proposed witness determinants with pruning at the requested powers."""
from collections import defaultdict
from itertools import permutations
from random import Random


def signed_terms():
    for perm in permutations(range(3)):
        n = sum(perm[j] > perm[i] for i in range(3) for j in range(i))
        yield perm, (-1)**n


TERMS = list(signed_terms())


def coefficient(edges, target):
    # Encode the exponent array as a mixed-radix integer.
    offsets = {}
    place = 1
    for label, counts in target.items():
        for c, power in enumerate(counts):
            offsets[label, c] = (place, power+1)
            place *= power+1
    cur = {0: 1}
    for e in edges:
        nxt = defaultdict(int)
        for perm, sign in TERMS:
            data = [offsets[t] for t in zip(e, perm)]
            if any(b == 1 for j, b in data):
                continue
            delta = sum(j for j, b in data)
            for n, value in cur.items():
                if all((n//j) % b < b-1 for j, b in data):
                    nxt[n+delta] += sign*value
        cur = nxt
    return cur.get(place-1, 0)


def check_witness(g, k, powers, random):
    b = len(powers)
    a = k-g-1-b
    B = [('B', i) for i in range(b)]
    A = [('A', i) for i in range(a)]
    S = [('S', i) for i in range(g+1)]
    target = {'E': (0, b+g+1, 0)}
    target.update({x: (1, 0, t) for x, t in zip(B, powers)})
    target.update({x: (1, 1, 0) for x in A})
    target.update({x: (1, 0, 0) for x in S})
    stack = [x for x, t in zip(B, powers) for _ in range(t-1)]
    random.shuffle(stack)
    edges = [('E', x, y) for x, y in zip(B[::2], B[1::2]) for _ in range(2)]
    for x, y in zip(A[::2], A[1::2]):
        edges.extend([(x, y, stack.pop()), (x, y, stack.pop())])
    if a % 2:
        edges.extend([('E', A[-1], stack.pop()), (A[-1], S[0], stack.pop())])
    for label in S[a % 2:]:
        edges.append(('E', label, stack.pop()))
    assert not stack and len(edges) == k
    assert abs(coefficient(edges, target)) == 2**(a//2 + b//2)
    degrees = sorted(map(sum, target.values()), reverse=True)
    assert sum(degrees[:k-g]) == 3*k-(g+1)
    return a % 2


def check():
    rng = Random(592)
    total = odd = 0
    for g in range(1, 8):
        for k in range(g+3, 31):
            for b in range(2, k-g, 2):
                balanced = [k//b + (i < k % b) for i in range(b)]
                cuts = [0]+sorted(rng.sample(range(1, k), b-1))+[k]
                irregular = [q-p for p, q in zip(cuts, cuts[1:])]
                for powers in (balanced, irregular):
                    odd += check_witness(g, k, powers, rng)
                    total += 1
    print('determinant witnesses', total, 'odd unpaired counts', odd)
    checks = 0
    for k in range(4, 151):
        for T in range(3, 17):
            for b in range(1, k):
                assert (T-1)*(b + max(0, k-(T-1)*b)) >= k
                checks += 1
    print('excess bounds', checks)


if __name__ == '__main__':
    check()
