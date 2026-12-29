"""Test the simultaneous equation selection and finite series lifts, modulo p."""
from itertools import combinations
from random import Random

rng = Random(87139)
p = 1009
order = 7


def inverse(a):
    n = len(a)
    aug = [row + [int(j == i) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        j = next((j for j in range(i, n) if aug[j][i] % p), None)
        if j is None:
            return None
        aug[i], aug[j] = aug[j], aug[i]
        t = pow(aug[i][i], -1, p)
        aug[i] = [x*t % p for x in aug[i]]
        for j in range(n):
            if j != i:
                aug[j] = [(x - aug[j][i]*y) % p for x, y in zip(aug[j], aug[i])]
    return [v[n:] for v in aug]


def evaluate(a, v):
    return [sum(c*x for c, x in zip(row, v)) % p for row in a]


def coefficient(tensor, line, degree):
    return sum(value * sum(line[k][i] * line[degree-t-k][j]
                           for k in range(degree-t+1))
               for t, layer in enumerate(tensor[:degree+1])
               for (i, j), value in layer.items()) % p


def trial(n, g):
    # At t=0 every pair i<j is a probe. Use one random system in the
    # common chart sum(line)=1, chosen to be simple at all n points.
    pairs = list(combinations(range(n), 2))
    while True:
        base = [dict(zip(pairs, [rng.randrange(p) for _ in pairs])) for _ in range(n-1)]
        inverses = []
        for s in range(n):
            jac = [[1]*n] + [[q.get(tuple(sorted((s, j))), 0)
                                for j in range(n)] for q in base]
            inverses.append(inverse(jac))
        if all(inverses):
            break
    # Higher coefficients preserve the first g square-zero lines, then
    # a random upper triangular change I+tN moves the whole system.
    change = [[rng.randrange(p) if i < j else 0 for j in range(n)] for i in range(n)]
    equations = []
    for q in base:
        out = [{} for _ in range(order+1)]
        for t in range(order+1):
            layer = q if not t else {pair: rng.randrange(p) for pair in
                                      pairs + [(i, i) for i in range(g, n)]}
            for (i, j), c in layer.items():
                left = [(i, 0, 1)] + [(h, 1, change[h][i]) for h in range(i)]
                right = [(j, 0, 1)] + [(h, 1, change[h][j]) for h in range(j)]
                for a, e, x in left:
                    for b, f, y in right:
                        if t+e+f <= order:
                            layer_out = out[t+e+f]
                            key = tuple(sorted((a, b)))
                            layer_out[key] = (layer_out.get(key, 0)+c*x*y) % p
        equations.append(out)
    retained = 0
    for s in range(n):
        line = [[int(i == s) for i in range(n)]]
        for t in range(1, order+1):
            line.append([0]*n)
            rhs = [0] + [-coefficient(eq, line, t) for eq in equations]
            line[t] = evaluate(inverses[s], rhs)
            assert sum(line[t]) % p == 0
            assert all(coefficient(eq, line, t) == 0 for eq in equations)
        off = [(line[t][i]+sum(line[t-1][j]*change[j][i] for j in range(n))) % p
               for i in range(n) if i != s for t in range(1, order+1)]
        if s < g:
            assert not any(off)
        retained += not any(off)
    return retained


if __name__ == "__main__":
    print("dimension preserved order trials lifted retained_after_undoing_frame")
    for n in range(2, 8):
        for g in range(1, min(4, n)):
            trials = 20
            retained = sum(trial(n, g) for _ in range(trials))
            print(n, g, order, trials, n*trials, retained)
