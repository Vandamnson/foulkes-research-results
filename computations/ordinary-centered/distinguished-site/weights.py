"""Independent small-endpoint check with two alphabets and the quotient correction."""
from collections import Counter
from functools import cache
from runpy import run_path
from pathlib import Path
base=Path(__file__).resolve().parents[1]
alg=run_path(str(base/'cubic-projection'/'counts.py'))
end=run_path(str(base/'distinguished-site'/'endpoints.py'))
reduce_weights,weyl,multiply=(alg[f] for f in ('reductions','weyl','multiply'))


@cache
def raw(n,x,y,g,sign):
    assert sum(x)-sum(y)==n*g
    if n==0: return int(not any(x+y))
    if n==1: return 1
    total=0
    for j in range(1,n+1):
        right=reduce_weights(y,j)
        for k,A in reduce_weights(x,j).items():
            for v,t in right.get(k-g,()):
                for u,s in A:
                    total+=sign**(j-1)*s*t*raw(n-j,u,v,g,sign)
    assert total>=0 and total%n==0
    return total//n


def compare(a,d,alpha):
    lam=tuple(a+x for x in alpha)+(a,)*(a-1-len(alpha))+((d,) if d else ())
    out=[]
    for n,degree in ((a,a+1),(a+1,a)):
        core=(a-d,) if n==a else (a,a-d)
        W=Counter({(x,y):p*q for x,p in weyl(alpha) for y,q in weyl(core)})
        ans=sum(c*raw(n,x,y,degree-a,(-1)**a) for x,y,c in multiply(W,len(alpha),len(core)))
        direct=end['pleth'](n,degree,lam,0)
        assert ans==direct,(a,d,alpha,n,ans,direct)
        out.append(ans)
    return out


if __name__=='__main__':
    for a in range(2,10):
        count=0
        for d in range(3):
            for alpha in end['shapes'](2*a-d,a//2,2*a):
                compare(a,d,alpha)
                count+=1
        print('a',a,'verified ordinary coefficients',2*count)
        raw.cache_clear()
    a=10
    for t in range(a+1):
        alpha=(2*a-t,)+((t,) if t else ())
        s,u=compare(a,0,alpha)
        assert s>0 and u>=s+(t==a)
        print('a',a,'alpha',alpha,'S T',s,u)
