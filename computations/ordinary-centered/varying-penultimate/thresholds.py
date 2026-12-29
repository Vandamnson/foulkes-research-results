#!/usr/bin/env python3
"""Check the dimensions, budgets and boundary cases of Proof.md.

Run with Python 3. No dependencies. These finite arithmetic checks do not
test the representation-theoretic argument. For g >= 4 every M in the allowed
interval is tested, including integers for which the invariant is not needed.
"""


def check(g, M):
    G, d0 = g + 1, 7
    S = 40 * G**2
    area = 225 * G**2 - 1
    P0G = (19 if g == 3 else 7)*g*M
    H = P0G + d0*M
    s = S - 60*G
    assert s > H + 10*G
    for q in range(d0):
        X = d0 - q
        Pmin = P0G + q*(M-1)
        # Worst possible rounding for any choice of support >= s.
        assert s - q - G*X >= Pmin
        assert G*X + M + g < 10*G
        P = s - q - G*X
        P -= (P-Pmin) % M
        assert P >= Pmin
        assert P + q - g > s - 10*G
        assert P + q + G*X <= s
        assert (P+q+X) - (P+2*q+X) + d0 == X
    Kg = 200*G**2
    K = Kg + (d0-Kg) % M
    assert K < 201*G**2 and K + g < area - g
    assert area - S - (K - 24*G**2) > g
    P0 = (15 if g == 3 else 7)*g*M
    assert max(P0, P0G) <= 15*G**2
    assert 24*G**2 - (M-1) - d0 - P0 - (M-1)*M >= g+2
    Rmax = P0 + d0 + (M-1)*M
    assert K//2 - 2*(S-1) > Rmax
    assert K - 24*G**2 - 2*M*M - (2*M+1)*(M-1) > Rmax
    assert 2*M-1 > g
    for r, case in [(1, 'single'),(M-1, 'pair'),(M,'block'),(2*M-1,'block'),(S-1,'block')]:
        if case == 'single':
            continue
        t = (r//2)*2 if case == 'pair' else M*(r//M)
        ell = r-t
        B0 = P0 + d0 + ell*M
        B1 = 2*M*t if case == 'pair' else t
        Y = K - B0 - B1
        assert Y >= 0 and Y % M == 0
        assert r + P0 + ell*(M-1) + B1-t + Y == K-d0
    return 1


def check_cases():
    # Possible counts for the first rank-G test. Equality leaves at least
    # one full probe on a squarefree list with cost exactly two.
    equality = 0
    g = 60
    for j in range(1,g+1):
        for f in range(j+1):
            for ell in range(min(7,j-f)+1):
                for k in range(j+1):
                    emin = max(f, 2*(j-k)+ell)
                    emax = 2*f+2*ell-2*k
                    if emin <= emax:
                        assert ell == 0 and f == j and emin == emax == 2*(j-k)
                        equality += 1
    return equality


if __name__ == '__main__':
    count = check(3, 4) + sum(check(g,M) for g in range(4,501) for M in range(g+1,2*(g+1)))
    print('PASS:',count,'(g,M) dimension and capacity checks for 3 <= g <= 500.')
    print('PASS:',check_cases(),'equality cases for 1 <= j <= 60 force a full probe on a list of cost two.')
