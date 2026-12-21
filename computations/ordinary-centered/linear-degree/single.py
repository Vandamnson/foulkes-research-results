"""Sections 4 and 5. Work at one grade throughout, including at a finite cap."""
from collections import Counter
from itertools import accumulate
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scalar-windows"))
from caps import factors, multiply
from characters import partitions


def series(shapes,D,m):
    beta = sum(i*n for lam in shapes for i,n in enumerate(lam))
    h,b = factors(shapes,D)
    one = [0]*(m+1)
    one[beta] = 1
    uncapped = multiply(one,h,True)
    return uncapped,multiply(uncapped,b,False),b,beta


def check():
    stats = Counter()
    for a in (320,480,640):
        V = a//2
        D = a-V//8
        for multiple in (2,4):
            m = a*multiple
            u = isqrt(m-1)+1
            B = 16*u
            for e in (0,a//4,a-V):
                size = a-e
                for lam in [[(size,)],[(2,1,1)]*(size//4),[(size-5,3,2)]]:
                    assert sum(map(sum,lam))==size
                    initial,f,nums,beta = series(lam+[(e,)],D,m)
                    assert min(nums)>=e+3*V//4
                    assert all(x<=y for x,y in zip(f,f[1:]))
                    assert f!=initial
                    stats["initial powers"] += int(beta>0)
                    groups = V//4
                    for v in range(groups):
                        assert all(f[i]>=2*f[i-B] for i in range(B,m+1))
                        stats["doubling"] += m-B+1
                        j = e+v+1
                        old = multiply(f,nums[v::groups],True)
                        new = multiply(multiply(f,[j],True),[D+j],False)
                        assert all(x<=y for x,y in zip(new,new[1:]))
                        assert all(x<=y for x,y in zip(old,new))
                        stats["steps"] += 1
                        stats["active steps"] += old!=f
                        f = new
                    assert f==series(lam+[(e+groups,)],D,m)[1]
                    assert all(x<=y for x,y in zip(initial,f))
                    stats["single grade endpoints"] += 1
    # Test (11) and the stronger discrete precursor to (12).
    for size in range(2,14):
        for mu in partitions(size,size):
            h,b = factors([mu],16)
            n = 144
            f = multiply([1]+[0]*n,h,True)
            A = list(accumulate(f))
            for s in range(1,n+1):
                assert s*f[s]<=size*A[s-1]
                stats["derivative"] += 1
                for z in [1,3,s//2]:
                    if not 0<z<s:
                        continue
                    assert s*f[s]*(s-z)**z<=size*A[s-z]*(s-z+size)**z
                    stats["shift"] += 1
    # Without a unit hook, the monotonicity needed for (11) can fail.
    f = multiply([1]+[0]*8,[4],True)
    assert 4*f[4]>sum(f[:4])
    stats["missing unit failures"] += 1
    for key in sorted(stats):
        print(key,stats[key])


if __name__=="__main__":
    check()
