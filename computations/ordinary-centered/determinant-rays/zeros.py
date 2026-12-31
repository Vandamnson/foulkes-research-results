"""Jacobi-Trudi against explicit character values and the zero list."""
from cubic import character, factor


def check(limit):
    counts = 0
    zeros = [set(), set()]
    for m in range(limit+1):
        for r in range(m+1):
            s = m-r
            if (r-s) % 3:
                continue
            D = (r+1)*(s+1)*(m+2)//2
            A = (1, -1, 0)[r % 3]
            B = ((m+2)*(s % 2 == 0) - (s+1)*(m % 2))//2
            if m >= 10:
                assert D - 9*abs(B) > 8
            for t in range(2):
                lam = m+t, s+t, t
                assert character(lam, 'unit') == D
                assert character(lam, 'cycle') == A
                assert character(lam, 'swap') == (-1)**t*B
                for p in range(2):
                    counts += 1
                    d = factor(lam, p)
                    parity = (p+t) % 2
                    assert 18*d == D + 8*A + 9*(-1)**parity*B
                    if not d:
                        zeros[parity].add((r, s))
    assert zeros == [{(0, 3), (1, 1)},
                     {(0, 0), (0, 6), (1, 1), (2, 2), (3, 0), (6, 0)}]
    print("Character checks for r+s <=", limit, "count", counts)
    for parity in range(2):
        print("Zeros at p+t =", parity, "mod 2", sorted(zeros[parity]))


if __name__ == "__main__":
    check(100)
