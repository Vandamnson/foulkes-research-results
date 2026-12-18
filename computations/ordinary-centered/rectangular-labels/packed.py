"""Rank-three rectangle coefficients by exact packed integer arithmetic."""
from functools import cache
from math import comb,log,pi,sqrt,exp
from itertools import permutations
assert __debug__


@cache
def coefficient(n,d):
    # Use one Python integer per (outer degree, y degree), packing the x
    # coefficients into disjoint fields. The z degree is then determined.
    assert n*d%3==0
    L=n*d//3
    h=L+2
    D=comb(d+2,2)
    B=comb(D+n-1,n)
    bits=B.bit_length()
    mask=(1<<(bits*(h+1)))-1
    field=(1<<bits)-1
    grid=[[0]*(h+1) for _ in range(n+1)]
    grid[0][0]=1
    # Complete homogeneous generating function over the triangular alphabet.
    # A partial coefficient for j<=n is bounded by binom(D+j-1,j)<=B.
    for y in range(d+1):
        for x in range(d-y+1):
            shift=x*bits
            for j in range(1,n+1):
                old=grid[j-1]
                new=grid[j]
                for v in range(y,min(h,(j-1)*d+y)+1):
                    new[v]+= (old[v-y]<<shift)&mask
    w=grid[-1]
    def weight(x,y):
        return (w[y]>>(bits*x))&field
    val=0
    for p in permutations(range(3)):
        sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        val+=sign*weight(L+p[0],L-1+p[1])
    assert 0<=val<=B
    return val


def scaled(n,d,x):
    # c_3 = sqrt(3)/pi. The centered staircase has squared length 2.
    D=comb(d+2,2)
    B=comb(D+n-1,n)
    V=n*(1+n/D)*d*(d+3)/12
    return (x/B)*V**4*pi/sqrt(3)*exp(1/V)


def main():
    print('Rank three, exact entries and ratios to the central main term')
    print('     a   b   log10(S)  log10(T)    S/main    T/main')
    for a,b in [(6,7),(8,9),(9,10),(12,13),(15,16),(18,19),(21,22),(24,25),(30,31),
                (6,12),(6,18),(6,30),(6,36),(9,36)]:
        s,t=coefficient(a,b),coefficient(b,a)
        assert s<=t
        def lj(x):
            return log(x,10) if x else float('-inf')
        print('  %4d %3d  %8.3f  %8.3f  %9.5f %9.5f'%
              (a,b,lj(s),lj(t),scaled(a,b,s),scaled(b,a,t)))


if __name__=='__main__':
    main()

