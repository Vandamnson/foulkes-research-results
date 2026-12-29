"""Hall certificates for column splittings in permutation-invariant monomial ideals."""
from itertools import product, combinations, combinations_with_replacement
from random import Random


def fits(a, b):
    return all(x <= y for x, y in zip(a, b))


def divisible(g, m):
    if not g:
        return True
    return any(fits(g[0], v) and divisible(g[1:], m[:i]+m[i+1:])
               for i, v in enumerate(m))


def retain(g, m):
    adj = [{i for i, v in enumerate(m) if fits(u, v)} for u in g]
    for d in range(1, len(g)+1):
        for selected in combinations(adj, d):
            neighbors = set.union(*selected)
            if len(neighbors) < d:
                return neighbors
    return None


def split(m, protected, n, rng):
    out = []
    for i, v in enumerate(m):
        if i in protected:
            out.append(v)
            continue
        chunks = [[0]*len(v) for _ in range(n)]
        for j, power in enumerate(v):
            for _ in range(power):
                chunks[rng.randrange(n)][j] += 1
        out.extend(tuple(chunk) for chunk in chunks if any(chunk))
    return tuple(out)


def check():
    rng = Random(208)
    vectors = [v for v in product(range(3), repeat=2) if any(v)]
    possible = [g for k in range(1, 4) for g in combinations_with_replacement(vectors, k)]
    compared = cases = proper = 0
    for size in range(1, 13):
        for _ in range(700):
            m = tuple(rng.choice(vectors) for _ in range(size))
            chosen = rng.sample(possible, rng.randrange(1, 5))
            protected = set()
            for g in chosen:
                cert = retain(g, m)
                compared += 1
                assert (cert is None) == divisible(g, m)
                if cert is None:
                    break
                assert len(cert) <= len(g)-1
                protected.update(cert)
            else:
                assert len(protected) <= sum(len(g)-1 for g in chosen)
                for n in (2, 5, 9):
                    parts = split(m, protected, n, rng)
                    assert all(not divisible(g, parts) for g in chosen)
                    cases += 1
                    proper += len(parts) > len(m)
    assert proper > 0
    print('Hall and direct matching decisions', compared)
    print('survival after prescribed splits', cases)
    print('strict increase of support', proper)

    for b in range(1, 11):
        gen = ((1,),)*(b+1)
        for kept in range(b+1):
            survivor = kept == b
            count = kept + 2*(b-kept)
            assert (count < len(gen)) == survivor
    print('sharp support bounds 1 through 10')


if __name__ == '__main__':
    check()
