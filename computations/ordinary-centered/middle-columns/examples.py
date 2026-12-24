"""Finite ordinary coefficients with two or three equal column heights after row three."""
from math import log
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import ordinary,trace
assert __debug__


def coeff(n,f,B,nu):
    v=ordinary(n,f,nu)
    return v[B]-v[B-1]


def main():
    print("a B q  m h  extra rows    S   T    ratio")
    count=0
    for a in (6,7,8):
        b=a+1
        B=int(a*a/(2*log(a)))
        for m in (2,3):
            q=a-1
            for h in (a-4,a-3):
                for G in ((1,),(2,),(2,1)):
                    tail=(q,)+tuple(m+x for x in G)+(m,)*(h-len(G))
                    if sum(tail)>21:
                        continue
                    assert len(tail)==1+h and sorted(tail,reverse=True)==list(tail)
                    assert a*b-B-sum(tail)>=B>=q and 2+len(tail)<=a
                    S=coeff(a,b,B,tail)
                    T=coeff(b,a,B,tail)
                    assert T>=S>=0
                    print(a,B,q,"",m,h,str(G).ljust(8),S,T,round(T/S,6) if S else "undefined")
                    count+=1
        trace.cache_clear()
    print("finite comparisons",count)
    assert count>=20


if __name__=="__main__":
    main()
