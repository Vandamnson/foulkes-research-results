"""Full-height tests with the intermediate parts on the three proposed scales."""
from math import comb
from itertools import permutations,combinations
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'volume-gain'))
from pairs import pair,direct
assert __debug__


def rank3(a,n,c,top):
    # Twist by c columns. Count at successive outer degrees for three
    # letters plus one deficit variable, retaining the two smaller powers.
    d=a*(a+1)//n-c
    deficit=0 if n==a else c
    x,y=top[1]+1,top[2]
    alphabet=sum(comb(d+j+2,2) for j in range(deficit+1))
    bits=comb(alphabet+n-1,n).bit_length()
    mask=(1<<(bits*(x+1)))-1
    field=(1<<bits)-1
    grid=[[[0]*(y+1) for _ in range(deficit+1)] for _ in range(n+1)]
    grid[0][0][0]=1
    for s in range(deficit+1):
        for v in range(min(y,d+s)+1):
            for u in range(min(x,d+s-v)+1):
                for h in (range(n,0,-1) if c%2 else range(1,n+1)):
                    for t in range(s,min(deficit,h*s)+1):
                        src=grid[h-1][t-s]
                        dest=grid[h][t]
                        for z in range(v,min(y,(h-1)*d+t-s+v)+1):
                            dest[z]+=(src[z-v]<<(bits*u))&mask
    out=0
    for p in permutations(range(3)):
        sign=(-1)**sum(p[i]>p[j] for i,j in combinations(range(3),2))
        for t in range(min(deficit,3)+1):
            for sub in combinations(range(3),t):
                first=top[1]+p[1]-1-int(1 in sub)
                second=top[2]+p[2]-2-int(2 in sub)
                if min(first,second)<0: continue
                out+=sign*(-1)**t*((grid[n][deficit-t][second]>>(first*bits))&field)
    assert out>=0
    return out


def run():
    count=pos=strict=small=0
    print('a   case  c     leading rows                 S                    T')
    for a in (5,6,8,10,12,14,16):
        b=a+1
        for case in (1,2,3):
            for c in ([1] if case==2 else [1,2]):
                if case==2:
                    t=max(3,round(.2*b*a**.6))
                    rows,S,T=pair(a,(t+1,t,t-1))
                else:
                    m=a*(b-c)
                    t=max(2,round(.17*b*a**(.75 if case==1 else 2/3))-c)
                    second=t+1 if case==1 else (m-t)//2
                    top=(m-t-second,second,t)
                    assert list(top)==sorted(top,reverse=True)
                    rows=tuple(p+c for p in top)
                    S=rank3(a,a,c,top)
                    T=rank3(a,b,c,top)
                label=rows+(c,)*(a-len(rows))
                assert sum(label)==a*b and list(label)==sorted(label,reverse=True)
                assert S<=T
                if a==5:
                    assert S==direct(a,b,label) and T==direct(b,a,label)
                    small+=2
                print('%2d   %d   %d  %18s  %17d   %18d'%(a,case,c,rows,S,T))
                count+=1
                pos+=int(bool(S))
                strict+=int(S<T)
    print('Full-height comparisons:',count,'positive sources:',pos,'strict:',strict)
    print('Independent unshifted endpoint checks:',small)


if __name__=='__main__':
    run()

