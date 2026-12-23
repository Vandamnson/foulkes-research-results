"""Column deficits. Extract exact coefficients by counting subsets and multisets."""
from math import log
from functools import cache
from finite import reference
assert __debug__


@cache
def table(cap,slots,M,Q,distinct):
    # DP in (number of sites, v, i). Empty monomial is a legitimate site.
    f = [[[0]*(Q+1) for _ in range(M+1)] for _ in range(slots+1)]
    f[0][0][0] = 1
    order = range(slots,0,-1) if distinct else range(1,slots+1)
    for i in range(min(Q,cap)+1):
        for v in range(min(M,cap-i)+1):
            for j in order:
                for w in range(v,M+1):
                    row = f[j][w]
                    prev = f[j-1][w-v]
                    for u in range(i,Q+1):
                        row[u] += prev[u-i]
    return f


def column(n0,h,c,M,Q):
    n = n0+h
    unmarked = table(c-1,n,M+1,Q,True)
    marked = table(c,h,M+1,Q,False)
    # Delta=(1-x)(1-u)(1-u/x)
    delta = [(0,0,1),(1,0,-1),(-1,1,-1),(1,1,1),(-1,2,1),(0,2,-1)]
    assert sum(d for v,i,d in delta)==0
    # For a column, h_p(R) with p>=2 cannot occur. With j single
    # deficits exterior Cauchy gives a complete symmetric function on H_c.
    # The other h-j letters contribute (-1)^(h-j) h_(h-j)(1,x,u).
    value = 0
    for j in range(h+1):
        sign = (-1)**(h-j)
        for dx,du,d in delta:
            for y in range(min(h-j,Q-du)+1):
                for x in range(min(h-j-y,M-dx)+1):
                    m,q = M-dx-x,Q-du-y
                    for v in range(m+1):
                        for i in range(q+1):
                            # When dx=-1 the sum can need M+1.
                            value += sign*d*unmarked[n-j][v][i]*marked[j][m-v][q-i]
    return value


def triangle(k,t):
    n = k+1+t*k*(k+1)//2
    M = sum(t*j*(t*j+1)//2 for j in range(k+1))
    Q = sum((k-j)*(t*j+1) for j in range(k+1))
    return n,M,Q


def compare():
    independent = 0
    strict = 0
    print('k t a b h S0 T0 S2 T2')
    for k,t,h,g in ((1,2,2,1),(1,2,4,2),(1,3,3,2),(1,4,2,3),
                    (2,2,1,2),(2,2,3,3),(2,3,2,2),(2,4,3,2)):
        n,M,Q = triangle(k,t)
        a,b = n+h,n+h+g
        assert a%2==0 and 2*M+4*a+Q+n-1<=a*b
        row = []
        for offset in (0,2*a):
            tail = (M+offset+1,Q+1)+(1,)*(n-3)
            lam = (a*b-sum(tail),)+tail
            for degree,cap in ((a,b),(b,a)):
                val = column(n,degree-n,cap,M+offset,Q)
                if sum(lam[2:])<=11 and degree<=11:
                    assert val == reference(lam,degree,cap), (lam,degree,val)
                    independent += 1
                row.append(val)
        assert row[:2]==[1,1] and 0<=row[2]<=row[3],row
        strict += 0<row[2]<row[3]
        print(k,t,a,b,h,*row)
        table.cache_clear()
    print('ordinary trace matches',independent)
    print('positive strict shifted pairs',strict)
    assert independent and strict


def sizes():
    print('k g h q/a B2*q/a^3 D*log(a)^5/a')
    for k in (22,24,28,32,64,128,256,512):
        n,M,Q = triangle(k,2**k)
        g = n//k**6
        h = g+(n+g)%2
        a,b = n+h,n+h+g
        assert (n+h)%2==0 and 2*M+Q+n-1<=a*(b-4)
        assert n-h>0 and 2**k*k<a-1
        assert g>=5
        print(k,g,h,f'{(Q+1)/a:.7f}',f'{(M+2*a+1)*(Q+1)/a**3:.8f}',
              f'{(g+h)*log(a)**5/a:.8f}')


if __name__=='__main__':
    compare()
    sizes()
