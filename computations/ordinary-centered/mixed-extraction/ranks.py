"""Compare the two extractions and the matching correction on an exterior basis."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'alternating-recovery'))
from operators import extract, corrected, weight, powers, clean, add, rank
assert __debug__

def double(M):
    K=Counter()
    for (u,U),x in extract(M).items():
        for (w,R),y in extract(U).items():
            K[u,w,R]+=x*y
    return clean(K)

def test(a,h,wt):
    X=[M for M in combinations(powers(h,a),a) if weight(M)==wt]
    L=[]; K=[]; B=[]; stacked=[]
    for M in X:
        k=double(M)
        diag=Counter()
        for (u,w,R),v in k.items():
            assert k[w,u,R]==v
            diag[add(u,w),R]+=v
        assert clean(diag)==extract(M,2)
        b=corrected(M)
        L.append(clean(diag))
        K.append(k)
        B.append(b)
        stacked.append({**{(0,t):v for t,v in k.items()},**{(1,t):v for t,v in b.items()}})
    ranks=[rank(Z,10009) for Z in (L,K,B,stacked)]
    assert ranks[0]<=ranks[1]<=len(X)==ranks[-1]
    if len(X)<=80:
        assert ranks==[rank(Z) for Z in (L,K,B,stacked)]
    print('a',a,'weight',wt,'source',len(X),'diagonal mixed B stacked',*ranks,
          'rational' if len(X)<=80 else 'modulo 10009',flush=True)

if __name__=='__main__':
    for a,h in [(2,2),(3,2),(3,3),(4,2),(4,3),(5,2),(5,3)]:
        test(a,h,tuple((a*a+h-1-j)//h for j in range(h)))
