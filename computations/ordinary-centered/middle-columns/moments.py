"""Two inverse gamma moments with blocks occupying both label sets."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'middle-area'))
from cycles import parts,hook,chi
from full import chi as other
assert __debug__


@cache
def expand(D,E):
    out={((),()):Q(1)}
    for p,q,b in [((2,),(),Q(1,3)),((),(2,),Q(-1,7)),((2,),(2,),Q(3,8)),
                  ((3,),(2,),Q(-5,17)),((2,),(3,),Q(1,11)),
                  ((2,2),(2,),Q(-3,11)),((3,),(3,),Q(2,13))]:
        temp=Counter()
        for (r,s),a in out.items():
            for i in range(max(D,E)+1):
                u=r+i*p
                v=s+i*q
                if sum(u)>D or sum(v)>E:
                    break
                key=tuple(sorted(u,reverse=True)),tuple(sorted(v,reverse=True))
                temp[key]+=a*b**i/factorial(i)
        out=temp
    return out


def inverse(D,l):
    return Q(D**l*factorial(D-l),factorial(D))


def main():
    t=Counter()
    for D in range(2,8):
        for E in range(2,8):
            for g in parts(D):
                for h in parts(E):
                    if max(len(g),len(h))>5:
                        continue
                    f=hook(g)*hook(h)
                    direct=Q(0)
                    z=Counter()
                    for (r,s),a in expand(D,E).items():
                        l,m=sum(r),sum(s)
                        rr=r+(1,)*(D-l)
                        ss=s+(1,)*(E-m)
                        direct+=a*other(g,rr)*other(h,ss)/f
                        z[l,m]+=a*chi(g,rr)*chi(h,ss)*Q(factorial(D)*factorial(E),
                            f*factorial(D-l)*factorial(E-m)*D**l*E**m)
                        t["power sum products"]+=1
                    joint=sum(a*inverse(D,l)*inverse(E,m) for (l,m),a in z.items())
                    assert direct==joint
                    t["joint identities"]+=1
                    t["different sizes"]+=D!=E
                    t["full support on both colors"]+=z[D,E]!=0
                    t["changed using only the first moment integral"]+=direct!=sum(
                        a*inverse(D,l) for (l,m),a in z.items())
    for k,v in t.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
