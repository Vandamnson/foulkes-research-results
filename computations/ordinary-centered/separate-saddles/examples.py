"""Full-height exact comparisons on a subproduct family, with and without row four."""
from pathlib import Path
from math import log
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'signed-integral'))
from endpoints import direct,pair,rank3
assert __debug__


if __name__=='__main__':
    checks=strict=positive=cross=0
    print('a   upper rows                     S                    T     remaining rows all 1')
    for a in (5,6,8,10,12,14,16,18):
        b=a+1
        t=max(3,round(.21*a**1.5*log(a)))
        for r in (3,4):
            if r==3:
                top=(a*a-2*(t-1),t-1,t-1)
                rows=tuple(i+1 for i in top)
                S,T=(rank3(a,n,1,top) for n in (a,b))
            else:
                fourth=round(.2*a**1.5)
                rows,S,T=pair(a,(t,t,fourth))
            label=rows+(1,)*(a-r)
            assert sum(label)==a*b and label==tuple(sorted(label,reverse=True))
            assert T>=S>=0
            if a==5:
                assert S==direct(a,b,label) and T==direct(b,a,label)
                cross+=2
            print('%2d  %18s  %18d   %18d'%(a,rows,S,T),flush=True)
            checks+=1
            strict+=int(S<T)
            positive+=int(S>0)
    print('Comparisons:',checks,'strict:',strict,'positive sources:',positive)
    print('Independent unshifted endpoints:',cross)
