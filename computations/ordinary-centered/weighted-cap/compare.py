"""Check the signed terms directly, and the transfer by stable Pieri sums."""
from collections import Counter
from functools import lru_cache
from heapq import heappush, heappop
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"minimum-difference"))
from minimum import weight, shifts, vectors, dot


@lru_cache(None)
def F(r, c, mu):
    return sum(v*weight(r, c, alpha) for alpha, v in shifts(mu))


@lru_cache(None)
def stable(r, mu):
    inner = max(1, 2*sum(mu))
    return F(r, inner, mu)


@lru_cache(None)
def G(r, mu):
    assert r >= 2
    value = stable(r, mu)-stable(r-1, mu)
    assert value >= 0
    return value


@lru_cache(None)
def donors(mu):
    out = {}
    for xi in product(*(range(y, x+1) for x, y in zip(mu, mu[1:]+(0,)))):
        k = sum(mu)-sum(xi)
        out.setdefault(k, []).append(tuple(t for t in xi if t))
    return out


def transfer(m, n, mu):
    lhs = sum(G(n, xi) for xi in donors(mu).get(m+1, ()))
    rhs = sum(G(m, xi) for xi in donors(mu).get(n+1, ()))
    assert lhs >= rhs
    return lhs-rhs


@lru_cache(None)
def omega(p, j):
    # Each monomial is reached by adding letters in nondecreasing order.
    heap = [(0, 0)]
    value = 0
    for _ in range(j):
        cost, start = heappop(heap)
        value += cost
        for k in range(start, len(p)):
            heappush(heap, (cost+p[k], k))
    return value


def table(a, b, mu):
    h = len(mu)
    return F(a, b, mu), F(b, a, mu), F(a, h, mu), F(b, h, mu)


def test():
    for a, b, mu, expected in [(3, 4, (3, 3), (0, 0, 1, 0)),
                                (4, 5, (7, 2, 1), (1, 2, 0, 0))]:
        assert table(a, b, mu) == expected
        print("Edges", a, b, mu, expected)
    count = Counter()
    examples = {}
    for h in range(2, 6):
        prices = [(2,)+q for q in combinations_with_replacement(range(2, 2*h+1), h-1)]
        for a in range(h+1, min(h+3, 7)+1):
            for b in (a+1, a+3):
                for t in range(a+comb(h, 2)+1):
                    for beta in vectors(h, t, t):
                        mu = tuple(v+1 for v in beta)
                        if h+t+mu[0] > a*b:
                            continue
                        if t < a+2*h-2:
                            p = prices[0]
                        else:
                            p = next((p for p in prices if
                                    dot(p, beta) < 2*(a+h)+omega(p, h-1)), None)
                        if not p:
                            continue
                        s, u, v, w = table(a, b, mu)
                        assert 0 <= s <= u
                        assert w >= v or (a == 3 and mu == (3, 3))
                        assert u-s == w-v+sum(transfer(m, n, mu)
                                            for m in range(h, a) for n in range(a, b))
                        count['exact identities'] += 1
                        count['positive sources'] += s > 0
                        count['negative virtual differences'] += w < v
                        count['needs unequal prices'] += p != prices[0]
                        if (a,b,mu) == (6,7,(11,5,1,1,1)):
                            assert (s,u,v,w) == (14,41,2,19)
                            assert stable(b,mu) == 57 and transfer(h,a,mu) == 10
                            print("Example", a, b, mu, "S T virtual", (s,u,v,w),
                                  "stable target", stable(b,mu), "transfer", transfer(h,a,mu))
                        if mu[0] <= a:
                            continue
                        loss = stable(b, mu)-u
                        assert loss >= 0
                        count['positive target losses'] += loss > 0
                        if loss and s:
                            key = 'unequal' if p != prices[0] else 'equal'
                            examples[key] = (a, b, mu, p, s, u, loss)
        print("Completed tail height", h, flush=True)
    for key in sorted(examples):
        print("Costs in half units, S T loss", key, examples[key])
    print(dict(sorted(count.items())))


if __name__ == "__main__":
    test()
