"""Test the additional terms when the number of sites is too small."""
from collections import Counter
from itertools import product
from functools import cache
from rows import expansion, correction, top_strings
from orbits import test, perms
assert __debug__


@cache
def weights(d, r, cap, costmax):
    """Return (cost, first core exponent) with cost=small degree minus sites."""
    if costmax < 0:
        return {}
    start = (0,)*len(cap)
    modes = []
    for a in product(*(range(n+1) for n in cap)):
        s,t = sum(a[:r]),sum(a[r:])
        n = d+t-s
        cost = s+t-1
        if 0 <= cost <= costmax and n >= 0:
            for p in (range(n+1) if d==2 else (0,)):
                modes.append((a,cost,p,False))
        if s+t > costmax:
            continue
        if (s,t) == (1,0):
            for p in ((-1,0) if d==2 else (0,)):
                modes.append((a,1,p,True))
        if (s,t) == (0,1):
            for p in ((1,0) if d==2 else (0,)):
                modes.append((a,1,p,True))
        if (s,t) == (1,1):
            modes.append((a,2,0,True))
    f = {(start,0,0):1}
    for amount,dc,dp,ext in modes:
        new = Counter(f)
        for (wt,c,p),value in f.items():
            while c+dc <= costmax:
                wt = tuple(x+y for x,y in zip(wt,amount))
                if any(x>y for x,y in zip(wt,cap)):
                    break
                c,p = c+dc,p+dp
                new[wt,c,p] += -value if ext else value
                if ext:
                    break
        f = {idx:n for idx,n in new.items() if n}
    return {(c,p):n for (wt,c,p),n in f.items() if wt==cap}


def wall(b,sigma,theta,d):
    e = 2+sum(sigma)-sum(theta)
    w = sum(sigma+theta)
    cut = b if d==1 else b+3
    f = Counter()
    for x,s in perms(len(sigma)):
        for y,t in perms(len(theta)):
            a = tuple(sorted(i+j for i,j in zip(sigma,x)))
            z = tuple(sorted(i+j for i,j in zip(theta,y)))
            if min(a+z,default=0)<0:
                continue
            for (cost,p),n in weights(d,len(a),a+z,w-cut).items():
                for j in (range(e+1) if d==2 else (0,)):
                    f[w-cost,p+j] += s*t*n
    if d==1:
        return sum(f.values())
    return sum(f[k,p]-f[k,p+1] for k in range(cut,w+1)
               for p in range(k+1,2*k+3-(b+4)) if p%2)


def obstruction():
    modes = [(s,t,p,2+t-s-p) for s in range(4) for t in range(6)
             for p in range(3+t-s) if s+t and (s,t)!=(1,0)
             and not (t==1 and s<=1 and 0<p<2+t-s)]
    def monomials(a,b,start=0):
        if a+b == 0:
            yield ()
            return
        for j in range(start,len(modes)):
            s,t,p,q = modes[j]
            if s<=a and t<=b:
                for tail in monomials(a-s,b-t,j):
                    yield (modes[j],)+tail
    data = [u for u in monomials(3,5) if sum(x[2]-x[3] for x in u)==0]
    fixed = [u for u in data if u==tuple(sorted((s,t,q,p) for s,t,p,q in u))]
    seq = top_strings((),(5,),10)
    assert (len(data),len(fixed),sum(seq[::2]))==(122,14,115)
    print("Balanced",len(data),"fixed",len(fixed),"spins 15 to 5",seq)


def check():
    cases = [(5,(h,),(h+2-e,)) for h in (2,3,4) for e in (0,1,2)]
    cases += [(7,(3,1),(6,)),(7,(2,2),(6,)),(7,(4,),(5,1)),(7,(4,),(4,2)),
              (7,(4,),(6,)),(7,(3,2),(6,)),(7,(3,2),(5,))]
    count = 0
    for b,sigma,theta in cases:
        S,T,A,B = test(b,sigma,theta,b==5)
        L = 2*sum(sigma+theta)-b-1
        u = wall(b,sigma,theta,1)
        z = wall(b,sigma,theta,2)
        raw = correction(sigma,theta,L)
        parts = expansion(sigma,theta,L,True)
        assert sum(parts[::2])-sum(parts[1::2]) == raw
        assert (A-S,B-T)==(u,raw+z),(b,sigma,theta,(S,T,A,B),u,raw,z)
        count += bool(z)
        print(b,sigma,theta,"S T A B",S,T,A,B,"losses",u,parts,z)
    assert count
    print(len(cases),"comparisons,",count,"with nonzero additional target term")


if __name__ == "__main__":
    check()
    obstruction()
