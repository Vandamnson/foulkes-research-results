"""Compare the four-variable increment series with a cycle average on E_M."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys
root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root/"third-width-transfer"), str(root/"binary-tableaux")]
from generation import eligible, shuffles
from increments import changes
assert __debug__


def part(a):
    return a[-1]>=0 and all(v>=w for v,w in zip(a,a[1:]))


def series(rho):
    assert 2<=rho[0]<=4
    y=tuple(sum(v>=i for v in rho) for i in range(1,5))
    c=Counter()
    for b in range(y[-1]+1):
        for a in range(5):
            for subset in combinations(range(4),a):
                d=tuple(v-b-a+(i in subset) for i,v in enumerate(y))
                if not part(d):continue
                for eps in product(range(2),repeat=4):
                    r=tuple(v-e for v,e in zip(d,eps))
                    if part(r):
                        c[b+a+sum(eps)+r[1]+r[3]]+=(-1)**sum(r)
    assert min(c.values(),default=0)>=0
    return sorted((m,e) for m,e in c.items() if e)


def verify():
    n=tested=shifted=0
    for length in range(1,10):
        for row in combinations_with_replacement(range(1,5),length):
            rho=row[::-1]
            if rho[0]<2:continue
            v=series(rho)
            assert [(m,e) for m,e in v if m<=13]==changes(rho,13)
            if rho.count(1)>1 or rho.count(3)>1:assert not v
            n+=1
            tested+=13-length
            if rho.count(2)>=2:
                assert series(tuple(sorted(rho+(2,),reverse=True)))==[(m+1,e) for m,e in v]
                shifted+=1
    print("shapes",n,"cycle comparisons above length",tested,"shifts",shifted)


def inspect(nu,b):
    entries=[]
    for t,h,r in shuffles(nu):
        for m,e in series(r):
            if m+t<=b:entries.append((t,h,m,e))
    crosses={m+t+1 for t,h,m,e in entries for u,k,n,i in entries
             if (t>u or t==u and h<k) and m+t+1==n+u}
    return entries,sorted(crosses)


def examples():
    for nu,b,expected in [((3,)*4,10,[10]),((5,)+(2,)*9,17,[14,15,16])]:
        v,c=inspect(nu,b)
        print("tail",nu,"crossing sites",c)
        assert c==expected
    for w in range(2,41):
        nu=(5,4,3)+(2,)*w+(1,)
        m=len(nu)
        assert eligible(nu)==(w>=6)
        v,c=inspect(nu,2*m+20)
        assert not c and v==[(1,4,m+i,1) for i in (3,4,5)]+[(3,2,m+3,1)]
        if w in (2,6,40):print("twos",w,"entries",v)
    count=0
    for q in (4,5):
        for m in range(3,16):
            for parts in combinations_with_replacement(range(1,q+1),m-1):
                nu=(q,)+parts[::-1]
                if not eligible(nu):continue
                if q==5 and max(nu.count(i) for i in (1,3,4))<2:continue
                active={(t,h) for t,h,r in shuffles(nu) if series(r)}
                assert len(active)<=1
                count+=1
    print("generation and support tests",count)


if __name__=="__main__":
    verify()
    examples()
