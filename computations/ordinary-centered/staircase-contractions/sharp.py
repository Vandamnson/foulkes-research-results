"""Test exact contraction ranks by integer elimination on products of minors."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'squarefree-wedges'))
from wedges import rank,dimension,cartan

assert __debug__

def run(M):
    c=Counter()
    for N in range(1,M+1):
        for h in range(1,min(N,4)+1):
            for inc in combinations_with_replacement(range(1,M+1),h):
                heights=inc[::-1]
                d=dimension(M,heights)
                actual=rank(M,N,heights)
                ok=all(v+i<=N for i,v in enumerate(heights,1))
                assert (actual==d)==ok and actual<=d,(M,N,heights,actual,d)
                if ok:
                    c['span']+=1
                    c['past rectangle']+=int(heights[0]+h>N)
                else:
                    c['loss']+=1
                    c['nonzero incomplete']+=int(actual>0)
                c['tests']+=1
                c['total ranks']+=actual
                cartan.cache_clear()
    print('M',M,dict(c),flush=True)

if __name__=='__main__':
    for M in range(1,6):
        run(M)
