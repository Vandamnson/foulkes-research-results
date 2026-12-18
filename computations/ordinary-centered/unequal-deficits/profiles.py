"""Exact binary characters with unequal deficits, by two routes."""
from pathlib import Path
import sys
from itertools import product
base=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(base/'deficit-comparison'),str(base/'mixed-center')]
from dual import dual,ambient,signed_cycles
from cluster import parts,hw,G,wedge,mul,add
from mixed import mixed,mixed_weight
assert __debug__


def column(n,f,k):
    out=()
    for i in range(k+1):
        if n-k+i>f: continue
        v=mul(mul(wedge(f-1,n-k+i),G(f,k-i)),G(i,1))
        out=add(out,v,(-1)**i)
    return hw(out)


def test():
    groups=types=positive=strict=checked=columns=lost=0
    for a in range(4,10):
        for q in (1,2,3):
            b=a+q
            for c in range(1,5):
                if q*c>7 or c>a: continue
                for M in range(min(c*3,9-q*c)+1):
                    for beta in parts(M,c):
                        if len(beta)>min(3,a-2): continue
                        S=hw(dual(a,b,c,beta))
                        T=hw(dual(b,a,c,(c,)*q+beta))
                        if c==1:
                            assert column(a,b,M)==column(b,a,M+q)==S==T
                            columns+=1
                        n=a*(b-c)+M
                        for k in range(n//2+1):
                            z=n-2*k
                            s=S.get(z,0)
                            t=T.get(z,0)
                            assert 0<=s<=t,(a,q,c,beta,z,s,t)
                            types+=1
                            positive+=s>0
                            strict+=s<t
                            if a<=5 and q==1 and c<=3 and M<=2 and len(beta)<=1:
                                x=(n-k,k)
                                assert s==mixed(a,b-c,(-1)**c,x,beta)
                                assert t==mixed(b,a-c,(-1)**c,x,(c,)*q+beta)
                                checked+=2
                        groups+=1
                        lost+=int(c>1 and M%2==1 and bool(S))
            signed_cycles.cache_clear()
            ambient.cache_clear()
            dual.cache_clear()
            mixed_weight.cache_clear()
    print('Binary profiles:',groups,'column equalities:',columns,'individual types:',types)
    print('Positive source types:',positive,'strict gains:',strict)
    print('Cross-checks against direct mixed weights:',checked)
    print('Noncolumn positive profiles with an odd total deficit:',lost)


if __name__=='__main__':
    test()

