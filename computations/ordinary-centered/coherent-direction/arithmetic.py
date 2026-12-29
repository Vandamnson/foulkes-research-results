"""Finite enumeration of (4), testing inequalities for every receiver type.

Use the pessimistic cost m beta_m, charging all actual switches also
when their cap is already attained. At the last level a gain pays just
one unit. The sole possible tie using Q is checked by actual donor
degrees below. These bounds test necessary conditions for survival.
"""
from collections import Counter
from itertools import product


def arithmetic():
    seen, kept = Counter(), Counter()
    for m, p in product(range(6), range(5)):
        if m+p < 3:
            continue
        D = 6
        h = m+p+1
        price = [0]
        for _ in range(D):
            price.append(4*(D+1)*(1+sum(price))+1)
        for kind in ("u", "exterior", "inside", "high", "special", "center"):
            if kind == "u":
                deg = (0,)
            elif kind == "special":
                deg = (m,) if m else ()
            elif kind == "center":
                deg = (2*D+3,) if p else ()
            elif kind == "high":
                deg = range(m+1, D+4)
            else:
                deg = range(m+1)
            for e, eps in product(deg, (0,) if kind == "u" else (0, 1)):
                q = h-eps if kind != "u" else 0
                for x, y, c in product(range(10 if m else 1),
                                       range(m+1-(kind == "special")),
                                       range(p+1-(kind == "center"))):
                    misses = x+y+c+e-q
                    if misses < 0:
                        continue
                    # Check μ=0, μ=1, μ≥2. For all three take the
                    # smallest possible L, which minimizes ΔS_D.
                    for mu in range(min(2, misses)+1):
                        seen[kind] += 1
                        s = mu-x-y+min(q, D)-min(e, D)
                        delta = mu+int(q >= m+1)-int(e >= m+1)
                        top = x
                        if kind == "exterior":
                            top = max(misses-y-c, e+x-m-1)
                        # Test delta coefficient 1/100.
                        val = (100*(top-y*price[m]+min(delta, 1)*price[m+1])+s)
                        if val > 0:
                            continue
                        kept[kind] += 1
                        assert delta <= 0
                        if kind == "center":
                            # The separate L -> infinity argument is
                            # needed to exclude the center in general.
                            continue
                        if kind == "u":
                            assert mu == 0 and (y or x == 0)
                            if not y:
                                assert val == 0 and misses == c
                        elif kind == "high":
                            assert mu <= 1
                            if mu:
                                assert eps == 1 and p == 0 and e >= 4
                        else:
                            assert eps == 1 and p == 0 and mu == 0 and m >= 3
                            if not y:
                                assert misses == 0 and e+x == m
                                if kind != "exterior":
                                    assert e == m
    print("receivers, tested, pass necessary inequalities")
    for kind in sorted(seen):
        print(kind, seen[kind], kept[kind])


def exterior():
    n = 0
    for m in range(3, 8):
        score = lambda d: min(m, d)+int(d >= m)
        for e in range(m+1):
            for donors in product(range(1, m+1), repeat=m-e):
                n += 1
                gain = score(m)-score(e)+sum(score(i-1)-score(i) for i in donors)
                if max((e,)+donors) < m:
                    assert gain == 1
                if gain <= 0:
                    assert m in (e,)+donors
    print("exterior degree checks", n)


if __name__ == "__main__":
    arithmetic()
    exterior()
