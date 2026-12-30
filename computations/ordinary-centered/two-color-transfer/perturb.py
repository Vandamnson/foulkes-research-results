"""Insert two independent pure hits into the original quadratic determinant test."""
import sys
from pathlib import Path
from itertools import product
from functools import reduce
from collections import Counter
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'simplex-cubic'))
from generators import Poly, variables


def times(*args):
    def mul(f,g):
        return Poly({m:c for m,c in (f*g).items() if m.count(6)<=1 and m.count(7)<=1})
    return reduce(mul,args,Poly(1))


def check(i,j):
    # Letters 0 and 1 are colors, letter 2 is the old direction.
    # Quadratic probe list spans the four remaining monomials.
    *letters, eps, delta = variables(8)
    u,v = letters[:3],letters[3:]
    f,g = [1,3,5],[2,-1,6]
    t,y,w = [2,4,1],[5,2,3],[8,1,7]
    pairs = [(0,1),(0,2),(1,2),(2,2)]
    def quad(a,b,h):
        r,s = pairs[h]
        return a[r]*b[s]+(a[s]*b[r] if r!=s else 0)

    def wedge(a,b,c,d):
        # Insert eps*z_1^2 in probe i, delta*z_2^2 in probe j.
        # Subtract the probe-column multiples before the last 2 by 2 minor.
        def rest(x,y):
            return (x[0]*y[0]-eps*quad(x,y,i), x[1]*y[1]-delta*quad(x,y,j))
        r,s=rest(a,b)
        p,q=rest(c,d)
        return times(r,q)-times(s,p)

    def S(a,b):
        return wedge(a,f,b,g)-wedge(a,g,b,f)
    a,b,U,V,T,Y=S(u,v),S(t,y),S(u,u),S(v,v),S(t,t),S(y,y)
    def D(l,r):
        x,z=S(u,l),S(v,l)
        a0,b0=S(u,r),S(v,r)
        return (times(U,V,S(l,r))-times(a,a,S(l,r))
                -times(V,x,a0)-times(U,z,b0)+times(a,x,b0)+times(a,z,a0))
    P=times(S(u,t),S(v,y))-times(S(u,y),S(v,t))+times(a,b)
    F=4*times(a,P,P)-2*times(U,V,b,P)-times(a,U,V,T,Y)
    R=4*times(a,b,D(t,y))+2*times(a,Y,D(t,t))
    def failures(pol):
        hits=Counter()
        result=times(S(w,w),pol)
        assert result.get((0,0,0,4,4,4),0)
        for mon in result:
            d=mon.count(6)+mon.count(7)
            uclean=max(mon.count(h) for h in (0,1))<=1
            vclean=max(mon.count(h) for h in (3,4))<=1
            if (uclean or vclean) and d<=1:
                hits[1]+=1
            if uclean and vclean:
                hits[2]+=1
        return sum(hits.values())
    assert failures(F+R)==0
    return failures(F)


if __name__=='__main__':
    missed=[check(i,j) for i,j in product(range(4),repeat=2)]
    print('ordered hits checked',len(missed),'wrong terms after correction',0)
    print('wrong terms before correction',sum(missed))
    assert sum(missed)>0
