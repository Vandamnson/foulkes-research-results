"""Full-height multiplicities via column removal and four-variable exterior powers."""
from math import comb
from itertools import permutations,combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import direct
assert __debug__


def alphabet(d,H):
    for z in range(min(d,H[2])+1):
        for y in range(min(d-z,H[1])+1):
            for x in range(min(d-y-z,H[0])+1):
                yield x,y,z


def exterior(d,k,H):
    # e_j[h_d] for all j<=k. The three nonfirst exponents are retained.
    # Inclusion in the ordered power gives the field-width bound.
    bits=(comb(d+3,3)**k).bit_length()
    field=(1<<bits)-1
    mask=(1<<(bits*(H[0]+1)))-1
    grid=[[[0]*(H[1]+1) for _ in range(H[2]+1)] for i in range(k+1)]
    grid[0][0][0]=1
    for count,(x,y,z) in enumerate(alphabet(d,H),1):
        shift=x*bits
        for j in range(min(k,count),0,-1):
            U=grid[j-1];V=grid[j]
            for t in range(z,min(H[2],(j-1)*d+z)+1):
                old=U[t-z];new=V[t]
                for v in range(y,min(H[1],(j-1)*d-t+z+y)+1):
                    new[v]+= (old[v-y]<<shift)&mask
    def get(j,x,y,z):
        if min(x,y,z)<0 or x+y+z>d*j: return 0
        return (grid[j][z][y]>>(bits*x))&field
    return get


def pair(a,tail):
    b=a+1
    label=(a*b-(a-4)-sum(tail),)+tail+(1,)*(a-4)
    assert list(label)==sorted(label,reverse=True)
    top=tuple(i-1 for i in label[:4])
    H=[top[i]+3-i for i in range(1,4)]
    s=exterior(a,a,H)
    t=exterior(a-1,b,H)
    S=T=0
    for p in permutations(range(4)):
        sign=(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))
        v=tuple(top[i]+p[i]-i for i in range(1,4))
        if min(v)<0: continue
        S+=sign*s(a,*v)
        for k,d,sgn in [(a,a,1),(b,1,-1)]:
            T+=sign*sgn*sum(t(k,v[0]-x,v[1]-y,v[2]-z) for x,y,z in alphabet(d,v))
    assert T>=S>=0,(a,tail,S,T)
    if a<=5: assert (S,T)==(direct(a,b,label),direct(b,a,label))
    return label[:4],S,T


def main():
    print('Full height, b=a+1, lower column length a-4, exact multiplicities')
    print(' a    first four parts                 S                      T')
    pos=0
    for a in (5,6,8,10,12,14,16):
        # Three rows on the same intermediate scale and an asymmetric variant.
        m=max(3,round(.18*a**(5/3)))
        for tail in [(m,m,m),(m+2,m,m-1)]:
            top,S,T=pair(a,tail)
            print('%2d %18s  %19d  %21d'%(a,top,S,T))
            pos+=int(bool(S))
    print('Positive sources:',pos,'direct Weyl endpoint checks:',4)


if __name__=='__main__':
    main()

