"""The two moment scales and the deletion of one contour letter."""
from fractions import Fraction as F
from math import prod
from pathlib import Path
from random import Random
import sys

from selection import variance
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"limiting-shape"))
from branch import parts


def kappa(beta):
    return (len(beta)**2-1)*variance(beta)


def complete(x, limit):
    vals = [1]+[0]*limit
    for letter in x:
        for i in range(1, limit+1):
            vals[i] += letter*vals[i-1]
    return vals


if __name__ == "__main__":
    rng = Random(28294)
    padded = omitted = scales = large = shifts = 0
    for n in (6, 7, 8, 9):
        for s in range(3, min(5, n-2)+1):
            N = n-s
            for size in range(17):
                for beta in parts(size, N, size):
                    plain = beta+(0,)*s
                    assert kappa(plain)-kappa(beta) == s*size+F(size*size*s, N*n)
                    rem = rng.randint(0, min(size, n*s))
                    x = list(plain)
                    for _ in range(rem):
                        j = rng.choice([i for i in range(n-1) if x[i] > x[i+1]])
                        x[j] -= 1
                    assert kappa(x) <= 2*kappa(plain)+2*rem**2+n*rem
                    padded += 1
    for r in (3, 4, 5):
        for h in range(1, r+1):
            for power in (1, 2, 3, 5):
                X = [F(6, 5) if i < h else F(i+1, i+2) for i in range(r)]
                X = [x**power for x in X]
                full, other = complete(X, 29), complete(X[1:], 29)
                for k in range(1, 30):
                    assert full[k]-X[0]*full[k-1] == other[k]
                    omitted += 1
    # n=u**12, s0=u, least secondary scale u**3; P can exceed sqrt(n).
    # The first two rows in the model have comparable positive shares.
    for u in range(3, 25):
        n, root, s0 = u**12, u**6, u
        s = 4
        for D in (u**8, u**9, u**11):
            mu = n-D
            beta_size = (n-s)*mu
            D0 = root*s0
            ds = (D, D, u**5, u**3)
            B = D*prod(ds[2:])
            P = F(D, min(ds))
            P0 = max(1, P*D0/D)
            assert D0 <= D and P0 < root and B > n
            for k in (0, mu-1, mu, mu+u, n, n+1, n+D):
                v, vp = F(abs(k-mu), D), F(abs(k-mu), D0)
                assert v <= vp and P*v <= P0*vp
                assert k <= n or vp >= v > 1
                scales += 1
                large += P > root
            for g in (1, 3, n//5):
                # At fixed total nd and fixed lower size, the upper size
                # determines the residual degree at either rank.
                b = n+g
                upper = n*b-beta_size
                for j, d in ((n, b), (b, n)):
                    assert d-F(beta_size, j-s) == F(upper-s*d, j-s)
                    shifts += 1
    assert large
    print("Padded/deleted shapes, omitted-letter identities:", padded, omitted)
    print("Scale inequalities, cases above sqrt(n), residual degrees:",
          scales, large, shifts)
