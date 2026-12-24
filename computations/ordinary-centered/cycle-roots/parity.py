"""Parity optimization and resummation in the transition equations."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod,log,log1p,fsum
from random import Random
assert __debug__


def maximum(odds):
    # A maximizer uses all odds above one, with at most one change for parity.
    pos=[v for v in odds if v>1]
    v=prod(pos,start=Q(1))
    if len(pos)%2:
        v*=max(1/min(pos),max((x for x in odds if x<=1),default=0))
    return v


def main():
    rng=Random(37491)
    cnt=Counter()
    for m in range(10):
        for _ in range(50):
            odds=[Q(rng.randrange(1,11),rng.randrange(1,11)) for j in range(m)]
            r=[u/(1+u) for u in odds]
            p0=prod(1-x for x in r)
            prob={I:prod(x if b else 1-x for b,x in zip(I,r))
                  for I in product((0,1),repeat=m)}
            assert sum(prob.values())==1
            even=max(v for I,v in prob.items() if sum(I)%2==0)
            assert even/p0==maximum(odds)
            cnt["even maxima"]+=1
            cnt["parity changes the maximum"]+=even<max(prob.values())
            cnt["empty set strictly suboptimal"]+=even>p0
            # Place the largest even weight immediately below one.
            weights={I:p*Q(19,20)/even for I,p in prob.items()}
            big=[I for I,p in weights.items() if not sum(I)%2 and p>Q(1,2)]
            J=tuple(int(q>1) for q in odds)
            if max(weights.values())>3:
                assert all(sum(a!=b for a,b in zip(I,J))<=1 for I in big)
                cnt["large odd maximum"]+=1
            else:
                assert all(all(not b or u>=Q(1,6) for b,u in zip(I,odds)) for I in big)
                cnt["bounded maximum"]+=1
            # General, possibly distributed, residual counts in (10).
            ell=Q(rng.randrange(2,11),10)
            z=sum(range(1,len(big)+1))
            q={I:(1-ell)*i/z for i,I in enumerate(big,1)}
            h=[ell*r[j]+sum(v for I,v in q.items() if I[j]) for j in range(m)]
            cols=sum(h)
            U=sum(sum(I)*v for I,v in q.items())
            assert U==cols-ell*sum(r)
            C=[Q(rng.randrange(1,10),7) for _ in range(4)]
            D=Q(rng.randrange(1,60),9)
            D0=D+sum(C)+cols
            R=3.5
            direct=(float(D/ell)-log(R)-2*log(ell)
                    +fsum(log1p(w/ell) for w in C)-log(p0))
            summed=(float(D0)-log(R)+float((1/ell-1)*D0)-2*log(ell)-float(U/ell)
                    -fsum(float(w/ell)-log1p(w/ell) for w in C)
                    +fsum(-log1p(-w)-float(w) for w in r))
            assert abs(direct-summed)<1e-11
            cnt["linear term cancellations"]+=1
            # Compare the two finite forms with ell=1 and no shift of height.
            for t in (-8,-1,2,7):
                old=max(log(even), t+fsum(log1p(w) for w in C))-log(p0)
                correction=(t+float(sum(C)+sum(r))
                            -fsum(float(w)-log1p(w) for w in C)
                            +fsum(-log1p(-w)-float(w) for w in r))
                new=max(log(maximum(odds)),correction)
                assert abs(new-old)<1e-11
                cnt["fixed-list comparisons"]+=1
                cnt["even branch"]+=new>correction+1e-10
                cnt["unconstrained branch"]+=new>log(maximum(odds))+1e-10
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
