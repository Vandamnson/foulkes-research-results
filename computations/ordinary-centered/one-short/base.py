"""Test both base characters and the marked construction by complementary minors."""
from itertools import combinations
from math import prod
import sys
sys.path.insert(0, "../spinor-transfer")
from kernels import G, add, clean, mul, string
from character import K, partial, coeff
from marked import PRIME, test


def eliminate(a):
    a = [list(row) for row in a]
    i, det = 0, 1
    for j in range(len(a[0])):
        k = next((k for k in range(i, len(a)) if a[k][j] % PRIME), None)
        if k is None:
            continue
        if k != i:
            det = -det
            a[i], a[k] = a[k], a[i]
        det = det*a[i][j] % PRIME
        inv = pow(a[i][j], -1, PRIME)
        for k in range(i+1, len(a)):
            v = inv*a[k][j] % PRIME
            if v:
                a[k] = [(b-c*v) % PRIME for b, c in zip(a[k], a[i])]
        i += 1
    return i, det if i == len(a) else 0


def projected(s):
    """Evaluate in the original variables and discard missing sites explicitly."""
    def stream():
        v = 1345+s
        while True:
            v = (v*v+17) % PRIME
            yield v
    r = stream()
    labels = tuple(range(s+1))
    t = [1+i*(i+1) for i in labels]
    # i is the double mark. Combine the two orderings of j and k.
    terms = []
    for i in labels:
        for j, k in combinations([u for u in labels if u != i], 2):
            rest = tuple(u for u in labels if u not in (i, j, k))
            order = (i, j, k)+rest
            sign = (-1)**sum(a > b for a, b in combinations(order, 2))
            h = sign*prod(t[b]-t[a] for a, b in combinations(rest, 2))
            terms.append((i, j, k, h*pow(t[k]-t[j], s-2, PRIME) % PRIME))
    for _ in range(s):
        X = [[1]*(s+1), t]+[[next(r) for i in labels] for j in range(s-2)]
        v = [0]*(s+1)
        # Four zero sites force each height-s minor to vanish.
        for k0 in range(4):
            for zeros in combinations(labels, k0):
                def minor(I):
                    J = [j for j in labels if j not in I]
                    mat = [[X[h][j] if h < 2 or j not in zeros else 0 for j in J]
                           for h in range(len(J))]
                    return (-1)**sum(I)*eliminate(mat)[1] % PRIME

                z = [minor((i,)) for i in labels]
                p = {}
                for j, k in combinations(labels, 2):
                    p[j, k] = minor((j, k))
                    p[k, j] = -p[j, k]
                for i, j, k, h in terms:
                    if s % 2:
                        u = z[i]*(z[j]*p[i, k]+z[k]*p[i, j])
                    else:
                        u = z[i]**2*p[j, k]
                    v[i] += (-1)**k0*h*u
        yield [sum(v[i]*t[i]**j for i in labels) % PRIME for j in range(s)]


def base(s, c, e):
    if e == 1:
        return clean(add(mul(string(s), G(s, c-s-1)),
                         mul(string(2), G(s, c-s-2)), -1))
    return mul(G(2, s-3), G(s, c-s))


def main():
    print("direct projected ranks modulo", PRIME)
    for s in range(5, 9):
        indices, det = test(s)
        from marked import rows
        matrix = [v for i, (_, v) in enumerate(rows(s), 1) if i in indices]
        assert eliminate(matrix) == (s, det)
    for s in range(4, 9):
        rank, d = eliminate(list(projected(s)))
        assert rank == s and d
        print(s, rank, d)
    n = 0
    for s in range(4, 10):
        for e in (1, 2):
            nu = (3,)*(s-3)+(3-e,)
            for c in range(s, s+6):
                assert K(s, c, nu) == base(s, c, e)
                n += 1
            partial.cache_clear()
            coeff.cache_clear()
    print("base checks by transverse Weyl extraction", n)


if __name__ == "__main__":
    main()
