"""Exact spectra and the power-sum test for signed highest weights."""
from functools import cache


@cache
def parts(m, cap):
    if m == 0:
        return [()]
    return [(x,)+p for x in range(1, min(m, cap)+1)
            for p in parts(m-x, x)]


def elementary(nu):
    # Sum of principal cdet eigenvalues on a full highest vector.
    z = [1, 0, 0, 0, 0]
    for x in reversed(nu):
        for j in range(4, 0, -1):
            z[j] += z[j-1]*(x+j-2)
    return z


def main():
    for n in range(4, 15):
        ntested = unbalanced = cubic = both = 0
        d = n-1
        # Work with twice the shifted exponents to avoid fractions.
        delta = list(range(d, -n, -2))
        for m in range(13):
            for p in parts(m, m):
                for q in parts(m, m):
                    if len(p)+len(q) > n:
                        continue
                    nu = p+(0,)*(n-len(p)-len(q))+tuple(-v for v in q[::-1])
                    k = [x+2*y for x, y in zip(delta, nu)]
                    D2, D3, D4 = (sum(x**j-y**j for x, y in zip(k, delta))
                                  for j in (2, 3, 4))
                    z = elementary(nu)
                    assert z[1] == -n
                    assert (z[3] == 0) == (D3 == 0)
                    tests = D3 == 0 and 2*D4 == D2**2 + 4*d*d*D2
                    assert tests == (z[3] == z[4] == 0)
                    assert tests == (len(p) <= 1 and len(q) <= 1)
                    ntested += 1
                    unbalanced += 2*max(len(p), len(q)) > n
                    cubic += D3 == 0
                    both += tests
        print(n, "cases", ntested, "one side longer than half", unbalanced,
              "third moment", cubic, "both moments", both)


if __name__ == "__main__":
    main()
