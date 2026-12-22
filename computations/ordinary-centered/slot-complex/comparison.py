"""Three ways to count: actual plethysm, cut signed series, cochain enumeration."""
from functools import cache
from itertools import permutations, product
from math import floor, log
from complexes import basis, label

assert __debug__


def weyl(shape):
    for sigma in permutations(range(len(shape))):
        vec = tuple(t-i+s for i, (t, s) in enumerate(zip(shape, sigma)))
        if min(vec, default=0) < 0:
            continue
        inv = sum(t > u for i, t in enumerate(sigma) for u in sigma[i+1:])
        yield vec, (-1)**inv


@cache
def trace(n, f, target, J, tag):
    """Newton recursion for symmetric powers of the signed alphabet in (8).
    J=-1 instead uses the actual finite one-site alphabet, with the first
    coordinate padded implicitly to degree f.
    """
    if n == 0:
        return int(not any(target) and tag == 0)
    if J == -1 and sum(target) > n*f:
        return 0
    value = 0
    for k in range(1, n+1):
        for point in product(*(range(t//k+1) for t in target)):
            rest = tuple(t-k*v for t, v in zip(target, point))
            size = sum(point[1:])
            if J == -1 or not size:
                if sum(point) <= f:
                    value += trace(n-k, f, rest, J, tag)
            elif size <= J:
                if k <= tag:
                    value += trace(n-k, f, rest, J, tag-k)
                if sum(point) > f and size*k <= tag:
                    # A virtual negative summand has minus sign in every power sum.
                    value -= trace(n-k, f, rest, J, tag-size*k)
    assert value % n == 0
    return value//n


def direct(n, f, shape):
    # All Weyl shifts at once, independently of the exterior complex.
    return sum(sign*trace(n, f, mu[1:], -1, 0) for mu, sign in weyl(shape))


def cut(n, f, B, nu, J):
    # Expand (1-q) and both reciprocal complete series in (8).
    total = 0
    r = len(nu)
    for beta, sign in weyl(nu):
        for subset in product((0, 1), repeat=2*r+1):
            e = sum(subset[:-1])
            if e > J:
                continue
            x = tuple(t-subset[i]-subset[r+i] for i, t in enumerate(beta))
            b = B+sum(subset[r:2*r])-subset[-1]
            if min((b,)+x) < 0:
                continue
            for h in range(J-e+1):
                total += sign*(-1)**sum(subset)*trace(n, f, (b,)+x, J, h)
    return total


@cache
def signed_counts(wt, n, f, J):
    # Enumerate cochains. For s=0 check the full, stable and support quotient
    # bases separately, for the unrestricted and the cut character.
    r = len(wt)-1

    def part(positive_and_upper, degree, quotient=False):
        v = h = 0
        for state in basis(wt, positive_and_upper, f, degree, quotient=quotient):
            c = (-1)**(state[2].bit_count()+degree)
            v += c
            if max(label(state, r)) <= J:
                h += c
        return v, h

    stable = part(sum(wt), 0)
    q = part(n, 0, True)
    full, trimmed = part(n, 0)
    assert (full+q[0], trimmed+q[1]) == stable
    for s in range(1, min(n, sum(wt)//(f+1))+1):
        v, h = part(n, s)
        full += v
        trimmed += h
    return full, trimmed, full-stable[0], trimmed-stable[1]


def run(a, b, B, nu, J):
    shape = (a*b-B-sum(nu), B)+nu
    assert tuple(sorted(shape, reverse=True)) == shape and 0 < J < a <= b
    out = []
    for n, f in ((b, a), (a, b)):
        values = [0]*4
        for beta, sign in weyl(nu):
            for i, v in enumerate(signed_counts((B,)+beta, n, f, J)):
                values[i] += sign*v
        assert values[0] == direct(n, f, shape) >= 0
        assert values[1] == cut(n, f, B, nu, J)
        out.append(values)
    actual, restricted, a2, r2 = (x-y for x, y in zip(*out))
    assert (actual, restricted) == (a2, r2)
    print((a, b, B, nu, J), tuple(out[0][:2]), tuple(out[1][:2]), (actual, restricted))
    return int(actual != 0), int(actual != restricted)


if __name__ == "__main__":
    cases = [
        (3, 4, 3, (2, 1), 2), (3, 5, 4, (2, 2), 2), (3, 5, 5, (4, 1), 1),
        (3, 5, 4, (3, 1), 2), (3, 6, 5, (5,), 2), (4, 4, 5, (2, 2), 3),
        (4, 5, 4, (2, 1, 1), 3), (4, 5, 5, (2, 2), 3),
        (4, 5, 5, (3, 1), 2), (4, 5, 4, (4, 1), 3), (4, 6, 5, (5,), 3),
        (4, 7, 6, (4,), 3), (5, 6, 4, (2, 2), 4), (5, 6, 5, (3, 2), 4),
        (5, 6, 6, (2, 1), 3), (5, 7, 5, (2, 2, 1), 4), (6, 7, 5, (3, 2), 4),
    ]
    print("(a,b,B,nu,J) (target,cut) (source,cut) (difference,cut)")
    positive, changed = map(sum, zip(*(run(*c) for c in cases)))
    assert positive and changed
    print("cases, nonzero differences, differences affected by cutoff", len(cases), positive, changed)
    print("Capacity checks for Section 9. No assertion about asymptotic onset.")
    for a in (512, 4096, 10**5, 10**6, 10**8):
        b, B = a+1, 2*floor(a*a/(2*log(a)))
        h = 3*a//8
        w, p = 2*h, 4*h-2
        capacity = (a-h-2)//2*(b//2*2)
        assert 0 <= B-w <= capacity and B-w == (B-w)//2*2
        assert a*b-B-p >= B >= w and h+2 <= a and p+w > 2*a
        assert B-a-1+p//2 >= 2 and p//2 <= 9*a//10
        print(a, "B", B, "p", p, "height", h, "capacity", capacity)
