"""Row action and budgets for the increasing-dimension construction."""
from itertools import product, combinations
from math import comb


def rows():
    pairs = list(combinations(range(3), 2))
    def wedge(M):
        return [[M[i][s]*M[j][t]-M[i][t]*M[j][s] for s, t in pairs] for i, j in pairs]
    tests = 0
    for u, v in product(range(-13, 14), repeat=2):
        A = [(1, u, v), (v, u, u+2), (u-1, 1, v)]
        B = wedge(A)
        det = A[0][0]*B[2][2]-A[0][1]*B[2][1]+A[0][2]*B[2][0]
        assert wedge(B) == [[det*c for c in row] for row in A]
        tests += 1
    print("double exterior square and determinant twist", tests)


def budgets():
    cnt = 0
    for d in range(32, 129):
        f = d//32
        assert 2*f+(d-1).bit_length() <= d//4
        assert 2*((d+9)//10) <= d//4
        assert comb(2*d-1, d) >= d**5
        for r, H, E, delta in product((2, 3, 4, 7), (0, d-1, 3*d+5),
                                     (0, 2, d+1), (0, 2*d-2, d+3)):
            g = d-r
            a = 10**14 + d%2
            b, c = a+g, a+d-2
            J = 2*a+r*(d-2)+E-delta
            N = J-H
            R = N-2*a
            n = 3*(r*d+H+E+delta+1)
            s = 3*d+d%2
            Q = d**2
            u = (Q-3*d-s+2*g)//2
            assert u >= 0 and Q-3*d-s-2*u == -2*g
            A = 2*d*((E+2*f-1)//(2*f))
            L = 32*d**2
            clear = [0]*d
            for i in range(H):
                clear[i%d] += 4
                clear[(i+1)%d] += 1
            for i in range(E):
                for j in range(3):
                    clear[(i+j)%d] += 1
            assert max(clear)-min(clear) <= 8 and sum(clear) == 5*H+3*E
            extra = 5*H+3*E+A+d*L
            m = 2*n+R+2*extra+s+3*Q-3*d
            sites = n+extra+s+Q+u
            assert 2*sites+R-2*g == m
            core = (d-2)*sites+m+H-E+delta
            assert core == d*(sites+r-2)
            assert core == ((r-2)*n+2*n+R+H-E+delta+g*n
                            +(d-1)*s+(d+1)*Q+(d-2)*u+d*extra-3*d)
            p = (N-m)//2
            assert sites+p == b and core+d*p == d*c
            h = 4*a//5
            gamma = (h, (N-h+1)//2, (N-h)//2)
            rho = [p+m-y for y in reversed(gamma)]
            assert min(rho) > 0 and sum(rho) == p+2*m
            assert rho[0]-rho[1] == gamma[1]-gamma[2]
            assert rho[1]-rho[2] == gamma[0]-gamma[1]
            w = 10*d+1
            l, e = zip(*(divmod(rho[i]-rho[i+1], w) for i in range(2)))
            mu = (e[0]+e[1], e[1], 0)
            nu = tuple(mu[0]-t for t in reversed(mu))
            z = rho[2]//(9010*d)
            t = 3*rho[2]+sum(mu)-2*m-z
            assert t+z+w*(l[0]+2*l[1]) == p
            assert t+2*m+z+sum(nu) == 3*(rho[2]+mu[0])
            cnt += 1
    print("budgets, core degree, row labels and interpolation congruence", cnt)


if __name__ == "__main__":
    rows()
    budgets()
