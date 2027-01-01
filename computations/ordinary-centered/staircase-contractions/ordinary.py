"""The combined height and staircase comparisons via centered characters."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'marked-restriction'))
from boundary import centered,pleth

assert __debug__

def counts(n,c,B,nu):
    q=nu[0]
    assert 2*B+sum(nu)<=n*c
    out=centered(n,0,(B,)+nu)-sum(centered(n-1,j,nu) for j in range(B-c))
    if B+q>2*c+1:
        assert B==q==c+1
        if c%2==0:
            rho=(B,)+nu
            # Every additional excessive slot consumes another full row.
            for j in range(2,rho.count(B)+1):
                out+=(-1)**j*centered(n-j,0,rho[j:])
    return out

def run(a,rows):
    c=Counter()
    for k in range(1,a-1):
        B=a+k
        for q in range(2,max(a-k,3*a+3-2*B)+1):
            for l in range(1,rows+1):
                for lower in combinations_with_replacement(range(1,q+1),l-1):
                    nu=(q,)+lower[::-1]
                    A=2*B+q<=3*a+3
                    wide=B+q<=2*a and l>=k
                    stairs=(B+q<=2*a and all(B+i+z<=2*a+2
                                            for i,z in enumerate(nu[:q],1)))
                    if not (A or wide or stairs):
                        continue
                    if k>=3 and A:
                        assert wide or stairs
                    delta=sum(i<=z for i,z in enumerate(nu,1))
                    old=(3*B+q<=4*a+3 or B+q+max(2,delta)<=2*a+2)
                    for b in range(a+1,B+1):
                        S=counts(a,b,B,nu)
                        T=counts(b,a,B,nu)
                        assert T>=S>=0,(a,b,B,nu,S,T)
                        if k>=2 and wide:
                            assert T>=centered(a,0,(B,)+nu)
                            c['uncapped source']+=1
                        if k>=3 and stairs:
                            assert T-counts(b-1,a,B,nu)>=S-counts(a,b-1,B,nu)==centered(a-1,B-b,nu)
                            c['steps']+=1
                        c['labels']+=1
                        c['strict']+=int(T>S)
                        c['outside previous two tests']+=int(not old)
                        c['sharp required']+=int(stairs and not wide and not old)
                        if a<=6:
                            lam=(a*b-B-sum(nu),B)+nu
                            assert S==pleth(a,b,lam,0) and T==pleth(b,a,lam,0),(a,b,lam,S,T,pleth(a,b,lam,0),pleth(b,a,lam,0))
                            c['direct']+=1
    print('a',a,'max height',rows+2,dict(c),flush=True)

if __name__=='__main__':
    for a in range(4,10):
        run(a,a-2 if a<=8 else 4)
        pleth.cache_clear()
        centered.cache_clear()
    for a,k,nu in [(9,4,(5,4,3)),(10,4,(5,5,5,5)),(12,5,(6,5,4,3)),(12,5,(5,)*5)]:
        B=a+k
        b=a+1
        q=nu[0]
        assert B+q<=2*a and (len(nu)>=k or all(B+i+z<=2*a+2 for i,z in enumerate(nu[:q],1)))
        S=counts(a,b,B,nu)
        T=counts(b,a,B,nu)
        assert T>S>0
        print((a,b),(a*b-B-sum(nu),B)+nu,'S T',S,T,flush=True)
