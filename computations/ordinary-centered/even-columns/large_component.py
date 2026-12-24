"""Find a high multiplicity on exterior powers and retain it after filling."""
from collections import Counter
from functools import cache
from itertools import combinations,combinations_with_replacement
from math import comb
from filling import fill,mult,transpose
from comparison import weyl
assert __debug__


@cache
def ext(w,d,m,odd):
    sub=list(combinations(range(w),d))
    make=combinations if odd else combinations_with_replacement
    out=Counter()
    for order in make(sub,m):
        c=tuple(sum(i in block for block in order) for i in range(w))
        out[c]+=1
    return out


def weyl_dimension(p):
    num=den=1
    for j,x in enumerate(p):
        for i in range(j):
            num*=p[i]-x+j-i
            den*=j-i
    assert num%den==0
    return num//den


def extract(w,groups,use_sign=True):
    pol={(0,)*w:1}
    target=1
    for d,m in groups:
        odd=bool(d%2 and use_sign)
        V=comb(w,d)
        target*=comb(V,m) if odd else comb(V+m-1,m)
        new=Counter()
        for p,x in pol.items():
            for q,y in ext(w,d,m,odd).items():
                new[tuple(i+j for i,j in zip(p,q))]+=x*y
        pol=new
    assert sum(pol.values())==target
    answer=Counter()
    for p in pol:
        if tuple(sorted(p,reverse=True))!=p:
            continue
        val=sum(sign*pol[q] for q,sign in weyl(p))
        assert val>=0
        if use_sign:
            assert val==mult(transpose(p),groups)
        if val:
            answer[p]=val
    assert sum(weyl_dimension(p)*x for p,x in answer.items())==target
    return answer


def main():
    seen=Counter()
    best=None
    for w in (3,4,5,6):
        for groups in (((2,2),),((2,2),(2,1)),((2,2),(2,2)),((2,1),)*4,
                       ((2,2),(2,1),(2,1)),((2,3),(2,2)),((3,2),(2,1))):
            found=extract(w,groups)
            seen["positive transpose matches"]+=len(found)
            if any(d%2 for d,m in groups):
                seen["controls changed when ignoring sign"]+=found!=extract(w,groups,False)
                continue
            sigma=max(found,key=found.get)
            amp=found[sigma]
            assert sigma[0]<=sum(m for d,m in groups)
            for budget in ((2,2,2),(2,2,1,1),(3,2,1),(1,1),(2,1,1)):
                if len(budget)>w:
                    continue
                b=budget+(0,)*(w-len(budget))
                extra=tuple(sorted((len(A),t) for A,t in fill(b).items()))
                for shift in range(w):
                    perm=sigma[shift:]+sigma[:shift]
                    y=tuple(sorted((p+q for p,q in zip(perm,b)),reverse=True))
                    shape=transpose(y)
                    value=mult(shape,tuple(sorted(groups+extra)))
                    assert value>=amp
                    seen["filled products"]+=1
                    seen["nontrivial starting multiplicities"]+=amp>1
                    seen["strictly larger multiplicities"]+=value>amp
                    case=(amp,value,groups,perm,b,shape)
                    best=max(case,best) if best else case
    for k,n in sorted(seen.items()):
        print(k,n)
    print("initial and final multiplicity, groups, placed weight, remainder, final shape",best)
    assert seen["nontrivial starting multiplicities"] and seen["controls changed when ignoring sign"]


if __name__=="__main__":
    main()
