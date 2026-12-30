"""First-order correction with nonzero trial motion and moving equation weights."""
from itertools import combinations
from random import Random

rng = Random(193)


def derivative(t, a, b):
    # Coefficient of the polarized contraction with a, a, b.
    i, j, k = t
    return 2 * (a[i]*a[j]*b[k] + a[i]*a[k]*b[j] + a[j]*a[k]*b[i])


def linear_part(f):
    # The residual here has degree at most five in the perturbation.
    return (45*(f(1)-f(-1))-9*(f(2)-f(-2))+f(3)-f(-3)) // 60


def jet(g, S, axes):
    n = g+2
    delta = {i: [rng.randrange(-17, 18) if i != v else 0 for v in range(n)] for i in S}
    hits = [(c,c,c) for c in range(g)]
    if tuple(range(g)) == S:
        # Old probe changes squarefree in the true colors.
        hits.extend([(c,g,g) for c in range(g)])
        hits.extend([(c,g+1,g+1) for c in range(g)])
        hits.append((g,g,g))
    counts = 0
    for i in S:
        for v in range(n):
            if v == i:
                continue
            j = next(t for t in S if t != i and t != v)
            t = (i,j,v)
            # Cubic t sees precisely the axis (i,v) in this chart.
            assert set(t) & set(range(g))
            weight = rng.randrange(1, 10)
            speed = rng.randrange(1, 10)
            jacobian = 2 * weight
            for hit in hits:
                def f(s):
                    a = [int(u == i)+s*delta[i][u] for u in range(n)]
                    b = [int(u == j)+s*delta[j][u] for u in range(n)]
                    return (weight+s*speed)*(derivative(t,a,b)+s*derivative(hit,a,b))
                assert f(0) == 0
                lin = linear_part(f)
                assert lin == delta[i][v] * jacobian
                corrected = delta[i][v] - lin // jacobian
                assert corrected == 0
                counts += 1
            axes.add((i,v))
    return counts


total = 0
for g in range(3,9):
    axes = set()
    count = sum(jet(g, S, axes) for S in combinations(range(g+2), g))
    assert len(axes) == (g+2)*(g+1)
    total += count
    print('gap', g, 'checks', count)
print('stationary first derivatives', total)
