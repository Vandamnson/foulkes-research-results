"""Numerical stress tests for the Schur complement, plus exact exponent checks."""
from itertools import combinations
import numpy as np


def adj(x):
    return np.conjugate(x.T)


def complex_normal(rows, cols):
    return (rng.standard_normal((rows, cols))+1j*rng.standard_normal((rows, cols)))/np.sqrt(2)


def check(r, l, huge):
    n = 5*r
    g = complex_normal(r, n)
    # Two separated groups. At the largest scale a few coefficients dwarf the rest.
    diag = np.r_[np.linspace(-2, -1, n//2), np.linspace(1, 2, n-n//2)]
    diag[0] -= huge
    diag[-1] += huge
    mat = (g*diag) @ adj(g)
    vals, vec = np.linalg.eigh(mat)
    ids = np.argsort(np.abs(vals))[:l]
    sigma = max(abs(vals[ids]))
    v = vec[:, ids]
    sub = list(combinations(range(r), l))
    i = list(max(sub, key=lambda s: abs(np.linalg.det(v[list(s)]))))
    j = sorted(set(range(r))-set(i))
    vinv = np.linalg.inv(v[i])
    assert np.max(np.abs(v @ vinv)) <= 1+1e-9
    assert np.linalg.norm(vinv, 2) <= np.sqrt(r*l)+1e-9
    z = mat-1j*sigma*np.eye(r)
    inv = np.linalg.inv(z)[np.ix_(i, i)]
    imag = (inv-adj(inv))/(2j)
    assert min(np.linalg.eigvalsh(imag)) >= .999/(2*sigma*r*l)
    gi, g0 = g[i], g[j]
    d = np.diag(diag)
    dc = d-(d @ adj(g0)) @ np.linalg.solve(z[np.ix_(j, j)], g0 @ d)
    sc = gi @ dc @ adj(gi)-1j*sigma*np.eye(l)
    assert np.linalg.norm(sc, 2) <= 2*r*l*sigma
    assert np.linalg.norm(sc @ inv-np.eye(l), 2) < 2e-6
    u, sv, _ = np.linalg.svd(dc)
    assert sv[3*r-1] >= .999
    x, y = gi[:l//2], gi[l//2:]
    assert np.linalg.norm(x @ dc @ adj(y), 2) <= 2*r*l*sigma
    projected = x @ u[:, :3*r]
    cov = (x @ dc) @ adj(x @ dc)
    assert min(np.linalg.eigvalsh(cov-projected @ adj(projected))) >= -1e-4


rng = np.random.default_rng(786256)
tests = 0
for r, l in [(6, 2), (9, 2), (9, 4), (12, 4), (16, 4)]:
    for huge in (0, 10, 1000):
        for iteration in range(8):
            check(r, l, huge)
            tests += 1
print("Numerical maximum-volume and Schur complement trials:", tests)

# Power counts in H, keeping all exponents integral or doubled.
rank, threshold, smoothing, width = 4, 24, 16, 40
trace_cost = 2*rank
sigma = threshold+trace_cost
block = sigma+2*rank
assert rank+width-block == 4
twice_loss = 2*(rank+rank)+(2*rank+1)
assert 2*smoothing-twice_loss == 7
assert 2*(22-smoothing) > 2*rank+1
assert 22 < threshold
print("Gap in exponents for the Gaussian block:", rank+width-block)
print("Twice the smoothing margin:", 2*smoothing-twice_loss)
