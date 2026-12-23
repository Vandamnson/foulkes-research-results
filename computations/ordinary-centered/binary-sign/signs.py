"""Trace the symmetric-slot projector on cohomology of ordered lines."""
from collections import Counter
from functools import cache
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import classes,chi
assert __debug__


@cache
def polys(m,size,q,w,graded):
    # Coefficients of power sums times m! size!, marked by H^1 count.
    # A k-cycle on k factors of H^1 has Koszul sign (-1)^(k-1).
    if not m:
        return {((),0):1} if not size else {}
    if size>q*m:
        return {}
    out = Counter()
    for k in range(1,m+1):
        for degree in range(min(q,size//k)+1):
            neg = degree>=w+2
            mult = abs(w-degree+1)
            if not mult:
                continue
            prev = polys(m-k,size-k*degree,q,w,graded)
            if not prev:
                continue
            factor = factorial(m-1)//factorial(m-k)*(factorial(size)//factorial(size-k*degree))
            factor *= mult * (-1 if graded and neg and not k%2 else 1)
            for rho,z in classes(degree):
                assert factor%z==0
                cy = tuple(x*k for x in rho)
                for (eta,v),coeff in prev.items():
                    key = tuple(sorted(cy+eta,reverse=True))
                    out[key,v+k*int(neg)] += coeff*(factor//z)
    return dict(out)


def dims(m,shape,w,graded):
    size = sum(shape)
    ans = Counter()
    for (eta,v),value in polys(m,size,shape[0],w,graded).items():
        ans[v] += value*chi(shape,eta)
    denom = factorial(m)*factorial(size)
    assert all(k>=0 and k%denom==0 for k in ans.values())
    return Counter({v:k//denom for v,k in ans.items() if k})


def main():
    stats = Counter()
    for q in (2,3,4):
        for L in range(4,8):
            for j in range(1,L-1):
                for f in sorted({0,L-2-j}):
                    shape = (q,)*(j+2)+(2,)*(L-2-j-f)+(1,)*f
                    if sum(shape)>20:
                        continue
                    E = sum(max(x-2,0) for x in shape)
                    for m in range(L,L+3):
                        for w in range(q-1):
                            signed = dims(m,shape,w,True)
                            plain = dims(m,shape,w,False)
                            stats["projected character pairs"] += 1
                            for v in set(signed)|set(plain):
                                assert w*v<=E
                                if v>E+1:
                                    assert signed[v]==0
                                    stats["forbidden degrees nonzero with wrong sign"] += 1
                                    if q>=3:
                                        stats["of these at width at least three"] += 1
                                stats["different dimensions"] += int(signed[v]!=plain[v])
                                stats["surviving at bound"] += int(signed[v]>0 and v==E+1)
                            if q>=3 and any(v>E+1 for v in plain):
                                print("shape",shape,"sites",m,"w",w,"cohomology",sorted(signed.items()),
                                      "without Koszul sign",sorted(plain.items()))
            polys.cache_clear()
    assert stats["of these at width at least three"] and stats["surviving at bound"]
    for name,n in sorted(stats.items()):
        print(name,n)


if __name__=="__main__":
    main()
