"""Direct Schur calculations at x+q=a, including the first-cohomology edge."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'marked-restriction'))
from boundary import centered,pleth

assert __debug__


def test(a):
    stat=Counter()
    for q in range(2,a+1):
        x=a-q
        for l in range(1,a-1):
            for lower in combinations_with_replacement(range(1,q+1),l-1):
                nu=(q,)+lower[::-1]
                I=centered(a-1,x,nu)
                for b in (a+1,a+2):
                    B=b+x
                    A=a*b-B-sum(nu)
                    assert A>=B
                    lam=(A,B)+nu
                    S,T=pleth(a,b,lam,0),pleth(b,a,lam,0)
                    before=(A-a,B)+nu
                    s0,t0=(pleth(a,b-1,before,0),pleth(b-1,a,before,0)) if A-a>=B else (0,0)
                    js,jt=S-s0,T-t0
                    assert jt>=js>=0
                    stat['steps']+=1
                    if A-B<a-1:
                        # At gap a-2 the crossing of the first two rows
                        # sorts to (B-1,B-1,nu) on the common square.
                        assert b==a+1 and A-B==a-2
                        c=pleth(a,a,(B-1,B-1)+nu,0)
                        assert js+c==I
                        stat['small gap']+=1
                        stat['nonzero correction']+=int(c!=0)
                        print('edge',a,q,'source, marked, correction',js,I,c)
                    else:
                        assert js==I
                    if b==a+1:
                        surplus=jt-js
                    else:
                        assert jt-js>=surplus
                        stat['strict after padding']+=int(jt-js>surplus)
    print(a,dict(stat),flush=True)

if __name__=='__main__':
    for a in range(4,8):
        test(a)
        pleth.cache_clear()
