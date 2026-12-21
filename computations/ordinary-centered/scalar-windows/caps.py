"""Finite checks of principal specialization, growth, and step (13)."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import partitions


def multiply(f, lengths, inverse):
    g = f.copy()
    for d in lengths:
        assert d>0
        if inverse:
            for i in range(d,len(g)):
                g[i] += g[i-d]
        else:
            for i in range(len(g)-1,d-1,-1):
                g[i] -= g[i-d]
    return g


def factors(shapes,D):
    hooks,nums = [],[]
    for lam in shapes:
        for i,t in enumerate(lam):
            for j in range(t):
                hooks.append(t-j+sum(u>j for u in lam[i+1:]))
                nums.append(D+1+j-i)
    return hooks,nums


def tableaux(lam,D):
    # Count semistandard tableaux by weight, directly by rows.
    f = [0]*(sum(lam)*D+1)
    def rec(i,prev,degree):
        if i==len(lam):
            f[degree] += 1
        else:
            for row in combinations_with_replacement(range(D+1),lam[i]):
                if all(a<b for a,b in zip(prev,row)):
                    rec(i+1,row,degree+sum(row))
    rec(0,(),0)
    return f


def check():
    stats = Counter()
    for D in range(1,6):
        for size in range(1,8):
            for lam in partitions(size,D+1):
                h,n = factors([lam],D)
                beta = sum(j*c for j,c in enumerate(lam))
                f = [0]*(size*D+1)
                f[beta] = 1
                assert multiply(multiply(f,h,True),n,False)==tableaux(lam,D)
                stats["tableaux"] += 1
    for v in (64,96,128,192):
        for l in (1,2,3):
            m,D,step = v*l,v+10,16*l
            for shape in [(l,), (1,)*l, (l+1,1)]:
                for e in (0,5,13):
                    shapes = [shape]*v+[(e,)]
                    hooks,nums = factors(shapes,D)
                    initial = multiply([1]+[0]*m,hooks+[1],True)
                    f = multiply(initial,nums,False)
                    assert min(nums)>=e+3*v//4
                    groups = v//4
                    for u in range(groups):
                        j = u+e+1
                        assert all(f[t]>=2*f[t-step] for t in range(step,m+1))
                        stats["doubling"] += m+1-step
                        old = multiply(f,nums[u::groups],True)
                        new = multiply(multiply(f,[j],True),[D+j],False)
                        assert all(i<=k for i,k in zip(old,new))
                        stats["cap steps"] += 1
                        stats["active steps"] += old!=f
                        f = new
                    h,n = factors(shapes[:-1]+[(e+groups,)],D)
                    assert f==multiply(multiply([1]+[0]*m,h+[1],True),n,False)
                    assert all(a<=b for a,b in zip(initial,f))
                    stats["endpoints"] += 1
    # If a numerator is too short, one pure site may not pay for its removal.
    f = multiply([1]+[0]*12,[1,1],True)
    bad = multiply(f,[2],True)
    paid = multiply(multiply(f,[3],True),[12],False)
    assert bad[2]>paid[2]
    stats["short numerator failures"] = 1
    assert stats["active steps"]
    for key in sorted(stats):
        print(key,stats[key])


if __name__=="__main__":
    check()
