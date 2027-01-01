"""Exact tests of the numerical reductions, independent of plethysm estimates."""
from math import prod


def shapes(size, length, cap):
    if length == 1:
        if size <= cap:
            yield (size,)
        return
    for head in range((size+length-1)//length, min(cap, size)+1):
        for rest in shapes(size-head, length-1, head):
            yield (head,)+rest


def numerator(rows, center):
    r = sum(x-y for i, x in enumerate(rows) for y in rows[i+1:])
    ordered = sum(max(x-y, 0) for x in rows for y in rows)
    assert ordered == r
    return r, r+sum((x-center)**2 for x in rows)


def paired(rows):
    n = len(rows)
    return prod(n+rows[i]-rows[-1-i] for i in range(n//2)), n**(n//2)


def weyl(rows):
    x = y = 1
    for j, v in enumerate(rows):
        for i, u in enumerate(rows[:j]):
            x *= j-i+u-v
            y *= j-i
    assert x % y == 0
    return x//y


def main():
    count = narrow = medians = padding = tight = tails = 0
    for a in range(2, 7):
        for b in range(a+1, 2*a+1):
            g, r = b-a, a//3
            for rows in shapes(a*b, a, 4*a if a < 6 else 2*a):
                count += 1
                padded = rows+(0,)*g
                excess = sum(max(z-b, 0) for z in rows)
                assert excess == sum(max(b-z, 0) for z in rows)
                ra, na = numerator(rows, b)
                rb, nb = numerator(padded, a)
                assert ra >= a*excess
                assert rb-ra == g*a*b and nb-na == 2*g*a*b
                assert nb >= a*excess+g*a*b
                if ra == a*excess and excess:
                    tight += 1
                pa, qa = paired(rows)
                for n in range(a+1, b+1):
                    p, q = paired(padded[:n])
                    # n J_n >= a J_a, without evaluating logarithms.
                    assert p**n * qa**a >= q**n * pa**a
                    padding += 1
                for rank in range(a, b+1):
                    middle = padded[rank//2]
                    top, bottom = paired(padded[:rank])
                    for k in range(a+1):
                        # Use u = J_rank/(k+1), clearing the positive
                        # denominator and raising to an integer power.
                        positive = max(0, sum(rows[k:])-(a-k)*middle)
                        scale = rank*(k+1)
                        assert (scale+positive)**(k+1)*bottom <= scale**(k+1)*top
                        tails += 1
                if b >= 2*a:
                    assert p*b**a == q*prod(b+x for x in rows)
                    assert weyl(padded)*q**g >= weyl(rows)*p**g
                if rows[0] <= 2*a:
                    narrow += 1
                    assert ra <= 2*(a-1)*excess
                    assert na <= 6*a*excess
                    assert a*excess + 2*g*a*b <= nb <= 6*a*excess + 2*g*a*b
                    assert max(abs(x-a) for x in padded) <= b
                    assert max(abs(x-b) for x in rows) <= 2*a
                    # v_a >= v_b - 5g.
                    assert (na+5*g*(a*a-1))*(b*b-1) >= nb*(a*a-1)
                mu = rows[a//2]
                assert mu <= 2*b
                if 2*mu >= a:
                    medians += 1
                    t = min(g, r)
                    assert p*4**t >= q*5**t
                    assert weyl(padded)*4**(r*g) >= weyl(rows)*5**(r*g)
    assert min(count, narrow, medians, padding, tight) > 0
    print("padded partitions", count)
    print("area tests across intermediate ranks and all cuts", tails)
    print("nonrectangular equalities R_a = a E", tight)
    print("width at most 2a", narrow)
    print("intermediate and final rank tests of n J_n >= a J_a", padding)
    print("median and Weyl product tests", medians)


if __name__ == "__main__":
    main()
