"""Recount labelled losses before the alternating binomial sum.

Each test fixes the assignments of the higher labels to output
positions. Only permutations among equal degrees remain as common
multiplicities. Fractions are exact throughout.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial as fac, prod

assert __debug__


def coefficient(a, k, movers, stay, linear, receiver, shift):
    # (input degree, output scalar degree) for each higher position.
    # The variable linear counts derivatives hitting the Z factors.
    alpha = F(k+1, 2*k+1)
    s = len(movers)
    factors = movers + stay
    total = F(0)
    for losses in product(*(range(n+1) for n, _ in movers)):
        returned = [l-n+v for l, (n, v) in zip(losses, movers)]
        if any(v < 0 for v in returned):
            continue
        all_losses = losses + tuple(n-v for n, v in stay)
        choices = prod(comb(n, l) for l, (n, _) in zip(all_losses, factors))
        e = sum(all_losses)
        for j in ([2] if shift else [1, 2]):
            g = j-linear
            left = receiver - (0 if shift else j-1)
            if min(left, g, e-g) < 0 or sum(returned)+left != e-g:
                continue
            for direct in range(left+1):
                extra = e-g-direct
                q = s+extra
                if 2+q < e:
                    continue
                assert q <= a-2
                # Extraction of the unassigned variables in T^(a-e).
                free = F(2*(-1)**q * fac(a-e), fac(a)*fac(2+q-e))
                diff = comb(j, linear)*fac(e)//fac(e-g)
                cycles = (-1)**extra * fac(extra)
                scalar = (1 if j == 1 else -alpha)*(-1)**(g+direct)
                total += (choices*free*diff*cycles*scalar*comb(e-g, direct))
    return total


def both(J, D, others, z, k):
    n = D-1
    r = sum(others)+D+z
    u = 2*k+z
    a = 2*k+r
    assert r % 2 and J == len(others)+1 and a-2 >= r+J-1
    alpha = F(k+1, 2*k+1)
    moved = [(v, v) for v in others]
    A, B, X, Y = [], [], [], []
    for shift in range(2):
        A.append(coefficient(a, k, moved+[(D, n-shift)], [], 0, 0, shift))
        B.append(coefficient(a, k, moved, [(n, n-shift)], 1, 0, shift))
        if n == J-1:
            X.append(coefficient(a, k, moved, [(J, 0)], 0, n-shift, shift))
        if n == J:
            X.append(coefficient(a, k, moved+[(D, 0)], [], 0, n-shift, shift))
            Y.append(coefficient(a, k, moved, [(n, 0)], 1, n-shift, shift))
    assert A[0] and A[1]
    assert B[0]/A[0] == F(u+1, D)
    assert B[1]/A[1] == 2*B[0]/A[0]
    if n == J-1:
        assert X[0]/A[0] == (-1)**(J+1)*(J+1)*(alpha*J-1)/comb(u+J, J-1)
        assert X[1]/A[1] == (-1)**(J+1)*F(J, comb(u+J-1, J-2))
        assert 2*abs(X[0]/A[0])+abs(X[1]/A[1]) < 1
    if n == J:
        t0, t1 = F(1, comb(u+D, D-1)), F(1, comb(u+D-1, D-2))
        for row, cross, scale in [(A, X, 1), (B, Y, 2)]:
            assert cross[0]/row[0] == (-1)**J*t0*(1-scale*alpha*(J+1))
            assert cross[1]/row[1] == (-1)**(J-1)*t1
    print("J D others z k =", J, D, others, z, k,
          " ratios B/A", *[str(b/c) for b, c in zip(B, A)],
          " exchange X/A", *[str(x/c) for x, c in zip(X, A)])


def stationary(s, v, k, z):
    moved = [(s, s)]*s
    a = 2*k + z + s*(s+v)
    N = a-s*s
    alpha = F(k+1, 2*k+1)
    shift = int(s > 2)
    stationary_degrees = [(s, s)]*(v-1)
    main = coefficient(a, k, moved, stationary_degrees+[(s, s-1-shift)], 0, 0, shift)
    alt = coefficient(a, k, moved, stationary_degrees+[(s, 0)], 0, s-1-shift, shift)
    assert main
    if s >= 3:
        assert abs(alt/main) == F(s-1, comb(N-2, s-2))
    else:
        assert abs(alt/main) == 2*abs(1-3*alpha/2)/(N-1)
    bound = abs(alt/main)
    if v > 1:
        balanced = coefficient(a, k, moved, stationary_degrees[1:]+[(s, 0),
                               (s, s-1-shift)], 0, s, shift)
        expected = 0 if shift else 3*abs(1-3*alpha)/comb(N-1, 2)
        assert abs(balanced/main) == expected
        bound += (v-1)*abs(balanced/main)
    assert bound < 1
    print("stationary test s v k z =", s, v, k, z, "sum of ratios", bound)


if __name__ == "__main__":
    for example in [(2, 3, [2], 0, 3), (2, 3, [4], 0, 4),
                    (3, 3, [3, 3], 0, 2), (3, 3, [3, 3], 2, 6),
                    (3, 4, [4, 5], 0, 3), (4, 4, [4, 4, 4], 1, 4),
                    (4, 5, [5, 5, 6], 0, 5), (4, 7, [5, 6, 7], 0, 5)]:
        both(*example)
    for example in [(2, 1, 2, 1), (2, 2, 3, 1), (2, 4, 4, 1),
                    (3, 1, 3, 1), (3, 2, 4, 0), (4, 2, 4, 1)]:
        stationary(*example)
