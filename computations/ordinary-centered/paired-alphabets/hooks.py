"""All strip sizes on a single hook by Jacobi-Trudi, with precision checks."""
from decimal import Decimal as D, localcontext
from fractions import Fraction
assert __debug__


def modify(series, num, den):
    # Multiply by (1-z)^num / (1+z)^den.
    values = series[:]
    for _ in range(num):
        for i in range(len(values)-1, 0, -1):
            values[i] -= values[i-1]
    for _ in range(den):
        for i in range(1, len(values)):
            values[i] -= values[i-1]
    return values


def exact_control():
    q = Fraction(32, 33)
    H, E = [Fraction(1)], [Fraction(1)]
    for i in range(1, 18):
        H.append(H[-1]/(1-q**i))
        E.append(E[-1]*q**(i-1)/(1-q**i))
    G, F = modify(H, 2, 4), modify(E, 4, 2)
    value = sum((-1)**j*G[j+1]*F[16-j] for j in range(17))/E[17]
    assert Fraction(-48804, 10**7) < value < Fraction(-48803, 10**7)
    print('exact control between -0.0048804 and -0.0048803', flush=True)


def compute(n, arm, leg, v, h, digits):
    with localcontext() as ctx:
        ctx.prec = digits
        q = D(n)/D(n+1)
        size = arm+leg+1
        H, E = [D(1)], [D(1)]
        for i in range(1, size+1):
            H.append(H[-1]/(1-q**i))
            E.append(E[-1]*q**(i-1)/(1-q**i))
        den = H[arm]*E[leg]*q**leg/(1-q**size)
        G = modify(H, v, h)
        F = modify(E, h, v)
        signed = sum((-1)**j*G[arm+1+j]*F[leg-j] for j in range(leg+1))/den
        predicted = q**(v*size)*((2-q**(-leg))/(2-q**(arm+1)))**h
        old = q**((v+h)*size)
        return tuple(format(x, ".12f") for x in (signed, predicted, old))


if __name__ == "__main__":
    exact_control()
    for e, v, h in [(0, 2, 4), (1, 4, 2)]:
        for n in (32, 128, 512, 1024):
            for arm, leg in [(n, 0), (0, n//2), (n, n//2)]:
                ans = compute(n, arm, leg, v, h, 90+n//2)
                assert ans == compute(n, arm, leg, v, h, 160+n//2)
                print("e", e, "n", n, "arm leg", arm, leg, "signed, formula, exponential", *ans)
