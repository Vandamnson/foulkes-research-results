"""Exact full-height adjacent counts after the determinant shift."""
from math import comb,isqrt,log
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed,mixed_weight,direct
assert __debug__


def trial(a,r):
    b=a+1
    c=a-isqrt(a)
    d=b-c
    m=a*d
    alpha=tuple(m//r+int(i<m%r) for i in range(r))
    lam=tuple(c+x for x in alpha)+(c,)*(a-r)
    S=mixed(a,d,(-1)**c,alpha,())
    T=mixed(b,d-1,(-1)**c,alpha,(c,))
    assert T>=S>=0 and sum(lam)==a*b
    if a<=5:
        assert S==direct(a,b,lam) and T==direct(b,a,lam)
    ratio='     -' if S==0 else '%6.3f'%((log(T)-log(S))/a)
    print('%2d %d %2d %16s  %12d  %18d  %s   %6.3f'%(
        a,r,c,str(lam[:r]),S,T,ratio,log(comb(a-r+c,c))/a),flush=True)
    mixed_weight.cache_clear()
    return S,T


if __name__=='__main__':
    count=positive=strict=0
    print('a  r  c       top rows                   S                T       log(T/S)/a   log(J ratio)/a')
    for a in range(5,14):
        for r in (3,4):
            S,T=trial(a,r)
            count+=1
            positive+=int(S>0)
            strict+=int(T>S)
    print('Labels:',count,'positive sources:',positive,'strict:',strict)
    print('Unshifted cross-checks at a=5:',4)
