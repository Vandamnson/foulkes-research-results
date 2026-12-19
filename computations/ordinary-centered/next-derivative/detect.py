"""Test Section 3 of S one degree higher, using exact binary orbit expansions."""
import sys
from pathlib import Path
from collections import Counter
from itertools import combinations
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'cap-separation'))
from steps import Z
from separate import high_profiles
from quotient import Eliminate,P

@cache
def distribute(alpha,t,x,y):
    # Basis is the orbit average on the independent z sites and an
    # ordinary monomial t on the other independent site.
    if not x+y:return {(alpha,t):1}
    i=int(not x)
    work=distribute(alpha,t,x-(1-i),y-i)
    out=Counter()
    for (a,(b,h)),v in work.items():
        out[a,(b+1,h+i)]+=v
        for j,(c,k) in enumerate(a):
            z=tuple(sorted(a[:j]+a[j+1:]+((c+1,k+i),)))
            out[z,(b,h)]+=v
    return out

def orbit(alpha):
    # Sum over the two ordered singled-out positions, including repeats.
    out=Counter()
    for i,(d,y) in enumerate(alpha):
        rest=alpha[:i]+alpha[i+1:]
        for j,t in enumerate(rest):
            for u,v in distribute(rest[:j]+rest[j+1:],t,d-y,y).items():
                out[u]+=(-1)**d*v
    return out

@cache
def independent(r,d,y):
    if d<0 or y<0 or y>d:return ()
    return tuple(((0,0),)*(r-k)+a for k in range(min(d,r)+1)
                 for a in high_profiles(k,d,y))

def ideal(r,L,y):
    for b in range(1,L-r+1):
        for h in range(min(y,b)+1):
            for s in range(min(y-h,r)+1):
                for coeff in independent(r,L-r-b,y-h-s):
                    row=Counter()
                    for subset in combinations(range(r),s):
                        a=tuple(sorted((u+1,v+int(i in subset))
                                       for i,(u,v) in enumerate(coeff)))
                        row[a,(b,h)]+=1
                    yield row

def check(p,e,y):
    r=p-2
    L=p+e
    A=Eliminate()
    B=Eliminate()
    for row in ideal(r,L,y):A.add(row)
    cost=len(A.rows)
    for shape in high_profiles(p,L,y):
        row=orbit(shape)
        B.add(row)
        A.add(row)
    expected=sum(Z(p,(L-i,i) if i else (L,)) for i in range(y+1))
    found=len(A.rows)-cost
    print(p,e,y,cost,len(B.rows),expected,found,expected-found,flush=True)
    if e<=p-4:assert found==expected
    distribute.cache_clear()

if __name__=='__main__':
    print('p e y ideal kernel Z gain loss')
    for p in (6,7,8):
        for e in (p-4,p-3):
            for y in range(2,min((p+e)//2,6)+1):check(p,e,y)
