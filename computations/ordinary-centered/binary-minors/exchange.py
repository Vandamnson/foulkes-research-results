"""Direct finite checks of three separate steps involving symmetrization."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, perm, prod
from operators import rank

def split(d,g):
    return [(tuple(int(j in I) for j in range(g)),k)
            for k in range(min(g,d)+1) for I in combinations(range(g),k)]

def small(j,g,v,a):
    # One transverse letter. Use the normalized orbit basis. Each edge
    # array has a count of ordered samples in each donor.
    assert 2*v*g<a+g and v<=j*j
    lists=[u for u in combinations_with_replacement(range(v+1),j) if sum(u)==v]
    denom=perm(a+g,g)**j
    for u in lists:
        col=Counter()
        for pat in product(*(split(h,g) for h in u)):
            coeff=prod(perm(h,k)*perm(a+g-h,g-k) for h,(_,k) in zip(u,pat))
            tail=[h-k for h,(_,k) in zip(u,pat)]
            new=[sum(t[r] for t,_ in pat) for r in range(g)]
            key=tuple(sorted(tail+new))
            col[key]+=coeff
        assert sum(col.values())==denom
        diag=col[(0,)*g+u]
        assert 2*diag>denom
        assert diag*(a+g)>=denom*(a+g-g*v)
        assert all(key[g:] in lists for key in col if key[g-1]==0)
    return len(lists)

def orders(p,g):
    # Enlarge the set of possible arrays to all counts meeting these
    # necessary bounds on the numbers of transverse letters moved.
    count=0
    for j in range(p+1):
        for v,i in product(range(j*j+1),range(min(g,p-j)+1)):
            s=j+i
            for u in range(i*s+1):
                for w in range(min((g-i)*(p-s),v+u)+1):
                    for f in range(v+u-w+1):
                        if not (i+w+f):
                            continue
                        vp=v+u-w-f
                        left=p*(p+1)-j*(j+1)+v
                        right=p*(p+1)-s*(s+1)+vp
                        assert vp<=s*s and (-s,vp)<(-j,v)
                        assert left-right>=i+w+f
                        assert left+max(0,g-i-f)>=g+right
                        assert left-(i+w)>=right
                        count+=1
    return count

def plane_column(degrees,w):
    # Binary transfer to a single empty receiver with ordered donors.
    m=len(degrees)
    out={}
    for choices in product(*[(0,1) if 0<h<d else (int(h==d),)
                             for h,d in zip(w,degrees)]):
        rr=tuple(h-k for h,k in zip(w,choices))
        v=prod(h if k else d-h for h,k,d in zip(w,choices,degrees))
        out[(sum(choices),rr)]=v
    return out

def binary(degrees,h,k,bound):
    # h designated first donors can have small binary degree. Outside
    # them use the first-exponent criterion of Section 9. Only the number
    # of remaining first letters is needed, so heterogeneous degrees work.
    assert all(d>=h for d in degrees[:h])
    assert min(degrees[h:])>=k+h
    def allowed(w):
        lowest=sorted(d-x for d,x in list(zip(degrees,w))[h:])
        return sum(lowest[:k])>=bound
    cases=[w for w in product(*(range(d+1) for d in degrees)) if allowed(w)]
    assert rank(plane_column(degrees,w) for w in cases)==len(cases)
    return len(cases)

def main():
    tests=sum(orders(p,g) for p in range(1,9) for g in range(1,7))
    print("earlier list transitions",tests)
    cols=sum(small(j,g,v,2*g*j*j+1)
             for j in range(1,5) for g in range(1,5) for v in range(j*j+1))
    print("normalized columns with strict diagonal dominance",cols)
    count=0
    for h,k,r in product(range(3),range(1,4),range(1,3)):
        degs=tuple(range(1,h+1))[::-1]
        degs=tuple(t+h-1 for t in degs)+(k+h,)*(k+r)
        if len(degs)>5:
            continue
        count+=binary(degs,h,k,k*h+k*(k-1)//2+1)
    print("admissible binary columns certified",count)
    # Each round of (11) is on p ordered donors, all of degree >= p.
    full=0
    for p in range(1,5):
        for r in range(3):
            degs=(p+r,)*p
            cols=product(range(p+r+1),repeat=p)
            size=(p+r+1)**p
            assert rank(plane_column(degs,w) for w in cols)==size
            full+=size
    print("unrestricted binary columns certified",full)
    print("All tests passed.")

if __name__=="__main__":
    main()
