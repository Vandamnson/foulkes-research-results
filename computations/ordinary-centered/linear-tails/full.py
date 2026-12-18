"""Full-height adjacent pairs, exact independent counts via determinant twisting."""
from math import comb,prod,factorial,exp,log,pi,sqrt
from itertools import combinations,permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import direct
assert __debug__


def packed(a,b,c,n):
    # Source has no lower variables after the determinant shift. Target
    # has one deficit c, so one extra grading suffices. The third upper
    # variable is determined by the first two, outer and deficit degrees.
    assert b==a+1 and n in (a,b)
    t=a*b//n-c
    m=0 if n==a else c
    L=n*t+m
    x=tuple((L+i)//3 for i in (2,1,0))
    H=x[0]+2
    alphabet=sum(comb(t+k+2,2) for k in range(m+1))
    bits=comb(alphabet+n-1,n).bit_length()
    mask=(1<<(bits*(H+1)))-1
    field=(1<<bits)-1
    grid=[[[0]*(H+1) for j in range(m+1)] for i in range(n+1)]
    grid[0][0][0]=1
    for j in range(m+1):
        for y in range(min(H,t+j)+1):
            for i in range(min(H,t+j-y)+1):
                shift=i*bits
                for k in (range(n,0,-1) if c%2 else range(1,n+1)):
                    for v in range(j,min(m,j+(k-1)*j)+1):
                        old=grid[k-1][v-j]
                        new=grid[k][v]
                        for h in range(y,min(H,y+(k-1)*t+v-j)+1):
                            new[h]+=(old[h-y]<<shift)&mask
    result=0
    for sigma in permutations(range(3)):
        sign=(-1)**sum(sigma[i]>sigma[j] for i,j in combinations(range(3),2))
        for q in range(min(m,3)+1):
            for sub in combinations(range(3),q):
                X=x[0]+sigma[0]-int(0 in sub)
                Y=x[1]+sigma[1]-1-int(1 in sub)
                if X<0 or Y<0: continue
                result+=sign*(-1)**q*((grid[n][m-q][Y]>>(bits*X))&field)
    assert result>=0
    return result,tuple(p+c for p in x)+(c,)*(a-3)


def scale(a,b,c,n):
    # Only the degree, dimension and factorial terms in (3) before
    # bounded factors, at the central shape. The ratio is diagnostic.
    L=a*b-(a-3)*c
    D=L/n
    J=1 if n==a else comb(n-3+c-1,c)
    return log(J)+n*log(.5*D**2)-log(factorial(n))


def run():
    cross=full=strict=positive=0
    print('  a   c   S digits   T digits     T/S         T/S divided by scale')
    for a in [4,5,6,7,8,10,12,14,16,18]:
        b=a+1
        for c in (a//2-1,a//2):
            S,x=packed(a,b,c,a)
            T,y=packed(a,b,c,b)
            assert x==y and S<=T
            if a<=5:
                assert direct(a,b,x)==S and direct(b,a,x)==T
                cross+=2
            full+=1
            strict+=int(S<T)
            positive+=int(S>0)
            if S:
                print('%3d %3d  %7d   %7d   %10.3g   %12.5f'%
                      (a,c,len(str(S)),len(str(T)),T/S,
                       T/S*exp(scale(a,b,c,a)-scale(a,b,c,b))))
            else:
                print('%3d %3d       zero  %7d   (source vanishes)'%(a,c,len(str(T)) if T else 0))
    print('Full height:',full,'positive sources:',positive,'strict:',strict)
    print('Direct Weyl endpoint checks:',cross)


if __name__=='__main__':
    run()

