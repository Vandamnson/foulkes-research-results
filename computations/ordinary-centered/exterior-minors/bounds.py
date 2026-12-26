"""Threshold tests, including parameter values at the extremes."""
from math import comb


def constants(m):
    k = m+3
    c,n = comb(k,2),comb(k,3)
    N = n-1-3*m
    u = N+1
    t = 9*u+m+4
    return c,N,2*u+n*(t-1)+1


def check():
    total = 0
    for m in range(2,24):
        c,N,Lstar = constants(m)
        for E in range(7):
            for H in range(7):
                D = E+H
                a = m+14+3*c+10*D+2*Lstar
                a += 1-a%2
                p = a+1-m
                g = a-D-c-2-2*N
                for delta in range(3):
                    assert 2*(a-D-c-1)-(p-delta+E)>=2*Lstar
                    assert a-D-c-1-g>2*N
                    for B in range(c+4+3*D+H):
                        if (p-delta+E-B)%2: continue
                        M = (p-delta+E-B)//2
                        # Both inequalities are weakest at maximum z.
                        z = c+1+D
                        L = a-M-z-(m+2)
                        assert L+M+z == p-3
                        assert 2*(L-E-B)==a-m-5+delta-3*E-B-2*z>=0
                        assert 2*(M-4*E-5)==a-m-9-delta-7*E-B>=0
                        total += 1
        for q in range(m+3,m+31):
            for h in range(m-1,q+1):
                assert q-m+1-(q-h)==h-m+1
                if h+int(h==m-1)<m+2: continue
                assert h>=m+2 and h-m-2<h-m
    print("aggregate bounds at least eligible odd a",total,"tests")
    print("added site counts for m=2..23 and q-m=3..30")


def family():
    for m in range(4,202,2):
        c,N,Lstar = constants(m)
        w0 = m+14+3*c+2*Lstar+2*N
        for w in (w0,w0+1,7*w0):
            b = (8*m+14)*w+4
            a = b-1
            rows = [(b+4,w),(b+2,a-1-9*w),(b-m,8*w),(0,1)]
            assert all(j%2==0 and k>0 for j,k in rows)
            assert sum(n for j,n in rows)==a and sum(j*n for j,n in rows)==a*b
            H = sum(max(j-b-3,0)*n for j,n in rows[:-1])
            E = sum(max(b-m-j,0)*n for j,n in rows[:-1])
            g = sum(n for j,n in rows[:-1] if j>b-m)
            assert (H,E,a-g)==(w,0,8*w+1)
            assert a>=m+14+3*c+10*(H+E)+2*Lstar
            assert a-g>=H+E+c+2+2*N
    print("297 family members for even m=4..200")


if __name__ == "__main__":
    check()
    family()
