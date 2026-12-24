"""Two varying ranks. Exact tied alternants and geometry of nested contours."""
from fractions import Fraction as Q
from math import comb, prod
from itertools import combinations

assert __debug__


def determinant(matrix):
    # Fraction-free elimination, allowing singular matrices.
    a=[row[:] for row in matrix]
    prev=sign=1
    for j in range(len(a)-1):
        if not a[j][j]:
            swap=next((i for i in range(j+1,len(a)) if a[i][j]),None)
            if swap is None:
                return 0
            a[swap],a[j]=a[j],a[swap]
            sign*=-1
        pivot=a[j][j]
        for r in range(j+1,len(a)):
            for k in range(j+1,len(a)):
                v=pivot*a[r][k]-a[r][j]*a[j][k]
                a[r][k],rem=divmod(v,prev)
                assert not rem
        prev=pivot
    return sign*a[-1][-1]


def binomial(L,u):
    return comb(L,u) if 0<=u<=L else 0


def wall(L,h):
    n=len(h)
    # Coefficient after multiplying by a Vandermonde and by
    # prod (1+x_i)^L. Also allow one copy of sum x_i.
    ans=[0,0]
    for row in range(-1,n):
        mu=[b-(j==row) for j,b in enumerate(h)]
        d=determinant([[binomial(L,b+j-i) for j in range(n)]
                       for i,b in enumerate(mu)])
        if row>=0 and row+1<n and h[row]==h[row+1]:
            # Consecutive shifted exponents have become identical.
            assert d==0
            continue
        numerator=denominator=1
        for i,b in enumerate(mu):
            for j in range(b):
                numerator*=L+i-j
                denominator*=b-j+sum(t>j for t in mu[i+1:])
        assert d>0 and numerator==d*denominator
        ans[row>=0]+=d
    return ans


def split_contours(a,step):
    # Integer grid in units rho=1. Neighboring groups are at least step apart.
    groups=[]
    for t in a:
        if not groups or t-groups[-1][-1]>=step:
            groups.append([])
        groups[-1].append(t)
    rects=[]
    for g in groups:
        for j,u in enumerate(g,1):
            rect=(g[0]-j,g[-1]+j,-j,j)
            assert rect[0]<u<rect[1] and rect[2]<0<rect[3]
            rects.append(rect)
    return rects


def separation(a,step):
    rects=split_contours(a,step)
    small=10**12
    for p,q in combinations(rects,2):
        if p[1]<q[0]:
            gap=q[0]-p[1]
        else:
            gap=min(p[0]-q[0],q[1]-p[1],p[2]-q[2],q[3]-p[3])
        assert gap>=1
        small=min(small,gap)
    extent=max(max(abs(lo-u),abs(hi-u),v) for u,(lo,hi,_,v) in zip(a,rects))
    assert extent<=step*len(a)
    return len(rects)*(len(rects)-1)//2,small


def main():
    matrices=terms=rectangles=pairs=0
    for m in (2,3,4,6,9,12,17,24):
        for n in (2,3,5):
            # Independent hook-content tests in both lists. Their product
            # gives the coefficient of one mixed insertion (sum x_i)(sum y_j).
            x=wall(32,tuple(13-i//3 for i in range(m)))
            y=wall(25,(8,)*n)
            assert x[1]*y[1]>0
            matrices+=m+n+2
            terms+=1
        print("column rank",m,"tested with scalar ranks 2, 3, 5")
    for size in (2,3,4,6,12,41,99,256):
        step=10*(size+1)
        for stride in (0,1,step-1,step,step+1,2*step):
            for a in ((stride*i for i in range(size)),
                      (stride*(i//4)+(step-1)*(i//5) for i in range(size))):
                p,gap=separation(list(a),step)
                assert gap>=1
                pairs+=p
                rectangles+=size
    # For factors whose individual relative changes are <= t, the
    # worst product change is <= (1+t)^p-1 <= 2*p*t for p*t <= 1/2.
    for u in (3,10,50,100):
        p=comb(u,2)+comb(6,2)
        t=Q(1,4*p)
        assert (1+t)**p-1<=2*p*t
    print("determinants including zero controls",matrices)
    print("pairs of ranks",terms)
    print("rectangles",rectangles,"boundary separations",pairs)


if __name__=="__main__":
    main()
