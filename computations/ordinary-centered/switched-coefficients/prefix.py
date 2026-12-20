"""Unequal donors, the derivative capacities and explicit families."""
from collections import Counter,defaultdict
from itertools import product,combinations_with_replacement
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"alternating-recovery"))
from operators import powers,weight,rank
from profiles import column
assert __debug__


def mixed(deg,h):
    a=len(deg)
    d=min(deg)
    blocks=defaultdict(list)
    for M in product(*(powers(h,t) for t in deg)):
        wt=weight(M)
        if wt==tuple(sorted(wt,reverse=True)):
            blocks[wt].append(M)
    total=Counter()
    for wt,words in sorted(blocks.items()):
        good=[]; bad=[]
        for M in words:
            r=sorted(x[0] for x in M)
            out=bad if any(r[i]>i for i in range(min(d+1,a))) else good
            out.append(column(M,1))
        m=rank(good)
        assert rank(good+bad)==m+len(bad)
        n=len(good)-m
        total.update(dict(words=len(words),excluded=len(bad),kernel=n))
        if n:
            for k in range(1,min(a,d)+1):
                assert sum(wt[1:k+1])>=k*d-comb(k,2)
    print("donors",deg,"letters",h,"dominant words, excluded, nullity",
          total["words"],total["excluded"],total["kernel"],flush=True)


def capacities():
    for a in range(2,13):
        count=covered=0
        for seq in combinations_with_replacement(range(a+1),a):
            if sum(seq)>=2*a:
                continue
            count+=1
            for j,x in enumerate(reversed(seq),1):
                assert x<=a+1-j
            covered+=1
        assert count==covered
        print("slots",a,"all profiles below twice the order",count)


def family(m,large):
    assert m>=2 and m%2==0
    a=(4*m*m if large else 4*m)+1
    g=2*m-1
    b=a+g
    r=g+1
    s=a-2*m-1 if large else r
    q=0 if large else m
    z=2*m*(q+1)
    lam=(a*b-(a-2)*s-2-z,s+z)+(s,)*(a-3)+(2,)
    assert s%2==0 and s>=r and lam==tuple(sorted(lam,reverse=True))
    assert sum(lam)==a*b and len(lam)==a
    # The square determinant. The next minor is on all but the last slot.
    used=[2]*a
    rows=[2]*a
    for i in range(a-1):
        used[i]+=s-2
        rows[i]+=s-2
    assert 2*q<=a
    for i in range(2*q):
        used[i]+=2*m
        rows[i%2]+=2*m
    assert max(used)<=b-2*m
    rows[0]+=sum(b-2*m-x for x in used)
    rows[0]+=2*m*(a-1)
    rows[1]+=2*m
    assert tuple(rows)==lam
    assert len({i*(a-i) for i in range(1,m//2+2)})==m//2+1
    slack=[sum(min(r,x) for x in lam[-j:])-j*j for j in range(1,g+1)]
    assert min(slack)==slack[0]==slack[-1]==1
    d=a+1-r
    k=1 if large else d
    left=sum(max(x-r,0) for x in lam[1:k+1])
    assert left<k*d-comb(k,2)
    if not large:
        assert sum(lam[1:])==10*m*m+2
    print("m",m,"a b",a,b,"first three",lam[:3],"tail",sum(lam[1:]),
          "prefix",k,"margin",k*d-comb(k,2)-left,"independent",m//2+1)


if __name__=="__main__":
    for deg,h in [((1,2,3),3),((2,2,3),3),((2,2,2,3),3),
                  ((3,3,3,4),2),((2,2,3,3,4),2),((1,1,2,2,3),3)]:
        mixed(deg,h)
    capacities()
    for m in (2,4,6,10,16,30):
        for large in (False,True):
            family(m,large)
