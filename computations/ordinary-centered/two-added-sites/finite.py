"""Finite comparisons in Proof.md, Section 6. Python 3.10+."""
from functools import cache
from itertools import combinations_with_replacement, product

assert __debug__


@cache
def strips(lam, step):
    """Triples (size, previous label, coefficient) for h_size(X^step)."""
    n = len(lam)
    beads = [part + n - i for i, part in enumerate(lam, 1)]
    choices = []
    for i, bead in enumerate(beads):
        stop = next((b for b in beads[i+1:] if (bead-b) % step == 0), -1)
        choices.append(range(bead, stop, -step))
    result = []
    for raw in product(*choices):
        ordered = sorted(raw, reverse=True)
        mu = tuple(x + i - n for i, x in enumerate(ordered, 1) if x + i > n)
        size, rem = divmod(sum(lam) - sum(mu), step)
        assert rem == 0 and len(set(raw)) == n
        crossings = sum(x < y for i, x in enumerate(raw) for y in raw[i+1:])
        result.append((size, mu, (-1)**crossings))
    return tuple(result)


@cache
def sites(n, lower, alt, exact, lam):
    """One Schur coefficient on n symmetric or alternating vector sites."""
    if n == 0:
        return int(lam == ())
    if len(lam) > n or sum(lam) < n*lower:
        return 0
    if exact and sum(lam) != n*lower:
        return 0
    if n == 1:
        return 1
    value = 0
    for step in range(1, n+1):
        cycle_sign = (-1)**(alt*(step-1))
        for r, mu, sign in strips(lam, step):
            if r >= lower and (not exact or r == lower):
                value += sign*cycle_sign*sites(n-step, lower, alt, exact, mu)
    quotient, remainder = divmod(value, n)
    assert not remainder and quotient >= 0
    return quotient


def joint(n, lower, alt, lam):
    """Euler characteristic of the contraction complex in rank < n."""
    assert len(lam) < n
    ans = 0
    for remove in product((0, 1), repeat=len(lam)):
        nu = tuple(x-d for x, d in zip(lam, remove))
        if all(x >= y for x, y in zip(nu, nu[1:])):
            ans += (-1)**sum(remove)*sites(n, lower, alt, False, tuple(filter(bool, nu)))
    assert ans >= 0
    return ans


def labels():
    # B < 4 at s=2. At s=3,4 the case B=s+1, L=s-1 can have r_i=s.
    # Include (4,2,3) for the derivative-order exception.
    for a, s, L in ((4,2,1), (4,2,2), (4,2,3), (5,2,2), (6,3,2), (8,4,3)):
        q, B = a+s, a-L
        for raw in combinations_with_replacement(range(1, q+1), a-2):
            tail = (q,) + raw[::-1]
            S = sum(max(0, x-a-1) for x in tail)
            T = sum(x <= a for x in tail)
            if T < S+s-1:
                continue
            if T-S-(s-1)+sum(max(0, a-x) for x in tail) != L:
                continue
            lam = (q+a*s-B,) + tail
            assert len(lam) == a and sum(lam) == a*q and lam[0] >= lam[1]
            yield a, s, L, lam


def main():
    print("a s L label at g=s | source J1 | ordinary target through a=6")
    checked = direct = 0
    for a, s, L, lam in labels():
        q = a+s
        rho = tuple(q-x for x in reversed(lam[1:]) if x < q)
        m = joint(a, 0, q % 2, rho)
        j = joint(a+1, s, q % 2, (q,)+rho)
        assert j >= m
        target = "-"
        if a <= 6:
            assert sites(a, q, 0, True, lam) == m
            target = sites(q, a, 0, True, lam)
            assert target >= j
            direct += 1
        print(a, s, L, lam, "|", m, j, "|", target, flush=True)
        checked += 1
    assert (checked, direct) == (13, 10)
    print("Checked", checked, "one-site comparisons and", direct, "ordinary pairs")


if __name__ == "__main__":
    main()
