"""Direct integer coefficient checks on the rank-one substitution."""
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod
from random import Random


def counts(n, labels):
    return tuple(labels.count(i) for i in range(n))


def minus(v, i):
    return tuple(a-(i == j) for j, a in enumerate(v))


def plus(v, i):
    return tuple(a+(i == j) for j, a in enumerate(v))


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def monomial(row, deg):
    return prod(u**e for u, e in zip(row, deg))


def falling(a, b):
    return prod(a-i for i in range(b))


def transfer(M, beta, gamma, nu, x, y, U):
    # Return T_M of x^beta y^gamma U^nu and its x dot partial_y.
    # Multiply linear forms in q, truncating coordinatewise at beta.
    m = len(x)
    r = sum(gamma)
    assert M >= r and min(beta+gamma+nu) >= 0
    zero = (0,) * m
    poly = {zero: (1, 0)}

    def multiply(constant, linear, derivative):
        out = {}
        for v, (a, b) in poly.items():
            s, t = out.get(v, (0, 0))
            out[v] = (s+a*constant, t+b*constant+a*derivative)
            for i, c in enumerate(linear):
                if c and v[i] < beta[i]:
                    w = plus(v, i)
                    s, t = out.get(w, (0, 0))
                    out[w] = (s+a*c, t+b*c)
        return out

    for _ in range(M-r):
        poly = multiply(1, x, 0)
    for j in range(m):
        # (1+qx)y_j - x_j(qy) has derivative x_j.
        for _ in range(gamma[j]):
            poly = multiply(y[j], [x[i]*y[j]-x[j]*y[i] for i in range(m)], x[j])
        for _ in range(nu[j]):
            poly = multiply(U[j], [dot(U, x) if i == j else 0 for i in range(m)], 0)
    return tuple(t*prod(map(factorial, beta)) for t in poly.get(beta, (0, 0)))


def point(rng, m):
    return tuple(tuple(rng.randrange(1, 10) for _ in range(m)) for _ in range(3))


def test_intertwining(rng):
    trials = harmonic = 0
    m, M = 5, 7
    for _ in range(72):
        x, y, U = point(rng, m)
        beta = counts(m, [rng.randrange(m) for _ in range(rng.randrange(5))])
        gamma = counts(m, [rng.randrange(3) for _ in range(rng.randrange(1, 6))])
        nu = counts(m, [rng.randrange(3 if trials % 2 else 0, m) for _ in range(3)])
        harmonic += not dot(gamma, nu)
        right = (M-sum(gamma)+1)*transfer(M, beta, gamma, nu, x, y, U)[1]
        left = 0
        for i, w in enumerate(gamma):
            if w:
                left += w*transfer(M, plus(beta, i), minus(gamma, i), nu, x, y, U)[0]
                if nu[i]:
                    right += w*nu[i]*dot(U, x)*transfer(
                        M, beta, minus(gamma, i), minus(nu, i), x, y, U)[0]
        assert left == right
        trials += 1
    print("differentiation including trace term:", trials, "trials,", harmonic, "harmonic")


def test_contents(rng):
    for m, r, K, p in [(5, 5, 4, 3), (7, 7, 6, 5), (7, 5, 6, 3), (5, 3, 4, 0)]:
        M = m+2
        nu = counts(m, [m-1]*p)
        scalars = []
        for j in range(min(r-1, K)+1):
            scalar = falling(M-r+1, K-j)*falling(M+1, j)
            scalars.append(scalar)
            for _ in range(3):
                x, y, U = point(rng, m)
                while x[0]*y[1] == x[1]*y[0]:
                    x, y, U = point(rng, m)
                left = right = 0
                for v in range(j+1):
                    coeff = (-1)**v*comb(j, v)
                    beta = (K-v, v)+(0,)*(m-2)
                    gamma = (r-1-j+v, j-v)+(0,)*(m-2)
                    left += coeff*transfer(M, beta, gamma, nu, x, y, U)[0]
                    right += coeff*monomial(x, beta)*monomial(y, gamma)*monomial(U, nu)
                assert right and left == scalar*right
        print("m r K p =", m, r, K, p, "scalars by second row:", *scalars)


def test_isolation(rng):
    # A full invariant input space in one row when the ambient operator is singular.
    m, r, L, p = 5, 5, 2, 3
    sites = tuple(range(m))
    basis = {}
    for S in combinations(sites, L):
        O = tuple(i for i in sites if i not in S)
        for places in combinations_with_replacement(sites, p):
            nu = counts(m, places)
            pattern = tuple(tuple(sorted(nu[i] for i in group)) for group in (S, O))
            gamma = tuple(nu[i]+(i in S) for i in sites)
            basis.setdefault(pattern, []).append((counts(m, O), gamma, nu))
    x = (1,) * m
    pivots = {}
    prime = 10009
    for step in range(1, len(basis)+8):
        _, y, U = point(rng, m)
        row = [sum(transfer(m+2, b, g, u, x, y, U)[1] for b, g, u in orbit)
               for orbit in basis.values()]
        for i in range(len(basis)):
            t = row[i] % prime
            if t == 0:
                continue
            if i in pivots:
                row = [(a-t*b) % prime for a, b in zip(row, pivots[i])]
            else:
                pivots[i] = [a*pow(t, -1, prime) % prime for a in row]
                break
        if len(pivots) == len(basis):
            break
    print("m r L p =", m, r, L, p, "inputs:", len(basis),
          "rank mod 10009:", len(pivots), "evaluations:", step)
    assert len(pivots) == len(basis)


if __name__ == "__main__":
    rng = Random(73)
    test_intertwining(rng)
    test_contents(rng)
    test_isolation(rng)
