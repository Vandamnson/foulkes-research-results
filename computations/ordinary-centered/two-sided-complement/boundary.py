"""Check the boundary of the mixed formula and old orders t = 0, 1."""
from collections import Counter
from check_identity import mixed, extract, first_corrections, direct, parts


def boundary():
    _, positive, result, _, _, _ = mixed(1, 3, 2, 1, 0, 1, 0)
    labels = ((3, 1), (0,), (), (1,))
    actual = direct(2, 3, 1, (4, 2))
    q = extract(positive, *labels)
    lower = q-first_corrections(positive, *labels)
    projected = extract(result, *labels)
    assert (actual, projected, lower) == (0, 1, 1)
    print("Outside the mixed cut hypotheses, actual, projected and lower expression",
          actual, projected, lower)


def source():
    counts = Counter()
    for t in (0, 1):
        for a, b in [(2,3), (2,4), (3,4), (3,5), (4,5), (4,6)]:
            q = b+t
            # At t=0 keep a dummy even letter and take its degree zero.
            # This forces l=h at every site.
            F, *_ = mixed(t, a, 1, 0, 3, 3, q%2)
            for lam in parts(a*b, a):
                rho = [q-u for u in lam[::-1]]
                theta = [u for u in rho if u>0]
                kappa = tuple(-u for u in rho[::-1] if u<0)
                tau = (theta[0],) if t else (0,)
                beta = tuple(theta[t:])
                if sum(beta)>3 or sum(kappa)>3:
                    continue
                raw = extract(F, tau, (), beta+(0,)*(3-len(beta)),
                              kappa+(0,)*(3-len(kappa)))
                actual = direct(b, a, 0, tuple(u for u in lam if u))
                L = max(kappa, default=0)
                shifted = tuple(v+L for v in rho if v+L)
                expect = (direct(t+L, a, (q+L)%2, shifted)
                          if shifted else int(q%2 == 0))
                assert raw >= actual == expect, (a,b,t,lam,raw,actual,expect)
                counts[t] += 1
                counts[2+t] += int(actual>0)
    for t in (0,1):
        print("t",t,"source and twist checks",counts[t],"positive",counts[t+2])


if __name__ == "__main__":
    boundary()
    source()
