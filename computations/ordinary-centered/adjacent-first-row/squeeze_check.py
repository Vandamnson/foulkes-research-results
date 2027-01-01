"""Check the two-mode formula on truncated normalized monomials.

Standard library only. Decimal arithmetic makes the reported tests deterministic.
The finite checks illustrate Squeeze section 1, not the large-a estimates.
"""

from decimal import Decimal as D, getcontext

getcontext().prec = 72
CAP = 320
T_MAX = 128
ROOT = [D(k).sqrt() for k in range(CAP + T_MAX + 5)]


def amplitudes(t, u, v):
    # First build [t,0] from its negative binomial formula.
    state = [D(1) / v ** (t + 1)]
    for k in range(CAP):
        state.append(state[k] * (u / v) * ROOT[t + k + 1] / ROOT[k + 1])

    # Apply Q^* = v z - u d/dy in the normalized monomial basis.
    output = [-u * ROOT[t + k] * coeff for k, coeff in enumerate(state)]
    for k, coeff in enumerate(state[:-1]):
        output[k + 1] += v * ROOT[k + 1] * coeff
    assert t > 0 or output[0] == 0
    return output


def test(r):
    u, v = r.sqrt(), (1 + r).sqrt()
    errors = []
    previous = [D(0)] * (CAP + 1)
    for t in range(T_MAX + 1):
        f = amplitudes(t, u, v)
        norm = sum(z*z for z in f)
        num_z = sum(k*z*z for k, z in enumerate(f))
        num_y = num_z + (t-1)*norm
        dy = [ROOT[max(t+k-1, 0)] * z for k, z in enumerate(f)]
        create_z = [D(0)] + [ROOT[k+1] * z for k, z in enumerate(f[:-1])]
        cy = sum(z*w for z, w in zip(dy, previous))
        cz = sum(z*w for z, w in zip(create_z, previous))
        pair = sum(z*w for z, w in zip(create_z, dy))
        errors.extend((
            abs(norm - 1),
            abs(num_y - t - r*(t+2)), abs(num_z - 1 - r*(t+2)),
            abs(cy - v*ROOT[t]), abs(cz - u*ROOT[t]),
            abs(pair - u*v*(t+2)), abs(num_y - cy*cy - 2*r),
            abs(num_z + norm - cz*cz - 2*v*v),
        ))
        previous = f
    assert max(errors) < D("1e-52")
    print(f"r={r} max absolute error < 1e-52 in {len(errors)} tests")


if __name__ == "__main__":
    print(f"two-mode ladder checks, 0 <= t <= {T_MAX}, z cutoff {CAP}")
    for ratio in ("0.0001", "0.003", "0.01", "0.05", "0.2"):
        test(D(ratio))
