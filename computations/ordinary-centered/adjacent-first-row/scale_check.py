"""Strict comparisons of powers, in thousandths. No numerical onset is used."""


def verify():
    checks = []

    def lt(lhs, rhs, name):
        assert lhs < rhs, (name, lhs, rhs)
        checks.append((rhs - lhs, name))

    # Common bounds and the spectral split
    j = 3
    y = 437
    cap = 525
    marks = 430
    gain = 525
    ordered = 500
    lt(480, 490, "initial ordered sites")
    lt(380, marks, "heavy donor count")
    lt(515, gain, "rank costs")
    lt(520, gain, "remaining gain")
    lt(500+j, 510, "partition chains")
    lt(ordered + 4*3, 515, "interpolation cost")
    lt(j, 5, "combined skew height")

    # Two-mode argument
    r = 440
    p = 450
    D = 998-r
    xloss = 1000-p
    lt(y, r, "light cutoff")
    lt(cap-r, 100, "two-mode truncation")
    lt(marks+cap-p, xloss, "omitted deficit thinning")
    lt(marks+cap-r, D, "exceptional excess change")
    lt(1000-2*r, D, "primary drift")
    lt(max(1000, marks+200), 2*D, "excess variance")
    lt(1000-p, D, "thinning versus loss")
    lt(gain+9, xloss, "label weight")
    lt(2*(1000-p-1), 1099, "internal compression")
    lt(1000+cap-r, 1099, "internal local cost")
    lt(1099, 2*xloss, "sorted upper rows")
    lt(1541-1000, xloss, "low deficit crossing")
    lt(1541-997, D, "low excess crossing")
    lt(j+2*(marks+cap-r), 1044, "earlier root multiplier")
    lt(marks+cap+max(0, cap-r), 1044, "earlier local errors")
    lt(max(2000-r+j, 1000+cap, 1000+gain), 1600, "contractions")
    lt(1610-1000, 620, "common loss")
    lt(1044-D, 487, "overshoot")
    lt(487, 490, "trimming cost")
    lt(490, ordered, "ordered sites after trimming")
    lt(ordered+6*3, xloss, "sparse interpolation")
    lt(550, D, "sparse restoration")

    # Transfer to a common receiver class
    k, L, donor = 380, 174, 432
    m = k+L
    q, V = 253, 1
    groups, block = 250, 130
    p = 460
    cap = 530
    xloss = 1000-p
    assert groups+block == k and q-groups == 3
    lt(435, y, "activation gain")
    lt(donor, 433, "post-derivative degrees")
    lt(k+2*L+1000-433, 1300, "activation commutator")
    lt(1300, m-5+997, "activation crossing")
    lt(1000-cap, 491, "smooth flags")
    lt(1000-491, cap, "ordered-site dephasing")
    lt(cap-p, 75, "Poisson truncation")
    lt(gain+9, xloss, "second label weight")
    lt(max(2000-2*p-2, 1000+cap-p, 2*(gain+9)), 1079,
       "old internal deficit terms")
    lt(max(1000+cap, 1000+gain), 1531, "old low deficit terms")
    lt(max(1000-p+1+j, gain+9+j), m, "earlier excess equations")
    lt(max(1000-p+1, gain+9), 600, "lower excess equations")
    lt(600, 997, "zero excess crossing")
    lt(1079, 2*xloss, "old deficit weight")
    lt(1531-1000, xloss, "old deficit crossing")
    lt(xloss, 550, "aggregate loss tail")
    lt(550, m, "positive receiver count and restoration")
    lt(550-donor, k, "inactive donors")
    lt(1000-2*q+V, 496, "rare interval size")
    lt(496, ordered, "final ordered sites")
    lt(m+q, k+donor, "rank-one transfer")
    lt(m+q-groups, block+donor, "positive transfer per group")
    lt(q, donor, "receiver versus donor mean")
    lt(max(2*block, block+donor, q+2*max(q, block)), block+2*donor,
       "quadratic commutator")
    lt(k+block, 515, "matrix coefficients")
    lt(1000+75, 1078, "final z operators")
    lt(1078, 2*xloss, "final deficit crossing")
    lt(ordered+6*3, xloss, "crowded interpolation")
    print("strict comparisons", len(checks))
    print("smallest positive exponent gap in thousandths", min(checks)[0])
    print("loss exponents in thousandths, sparse and crowded", D, m)


if __name__ == "__main__":
    verify()
