"""Rational highest-space checks for both derivative tests and the two marked kernels."""
import sys
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
from math import prod,comb
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"alternating-recovery"))
from operators import powers,steps,weight,clean,rank
from profiles import column
assert __debug__


def check(degrees,h,q):
    groups=defaultdict(list)
    for L in product(*(powers(h,n) for n in degrees)):
        wt=weight(L)
        if wt==tuple(sorted(wt,reverse=True)):
            groups[wt].append(L)
    total=Counter()
    for w,words in groups.items():
        ok=[]; bad=[]
        for L in words:
            if q==1:
                e=min(degrees[1:])-1
                illegal=any(x>i for i,x in enumerate(sorted(u[0] for u in L[1:])[:e],1))
            else:
                d=min(degrees)
                illegal=any(x>=i*q for i,x in enumerate(sorted(u[0] for u in L)[:d//q],1))
            (bad if illegal else ok).append(column(L,q))
        r=rank(ok)
        assert rank(ok+bad)==r+len(bad)
        null=len(ok)-r
        if null:
            upto=min(e,len(degrees)-1) if q==1 else min(d//q,len(degrees))
            for k in range(1,upto+1):
                bound=k*e-comb(k,2) if q==1 else k*(d+1)-q*comb(k+1,2)
                assert sum(w[1:k+1])>=bound
        total.update(columns=len(words),excluded=len(bad),kernel=null)
    print("degrees",degrees,"letters",h,"power",q,"dominant columns / excluded / nullity",
          total["columns"],total["excluded"],total["kernel"],flush=True)


@cache
def transfer(L,g,omit):
    # Marked slot first. Omit one edge to the last receiver if requested.
    if not g:
        return {((),L):1}
    out=Counter()
    for (R,M),w in transfer(L,g-1,False).items():
        for choices in product(*(steps(x,int(i!=0 or not omit)) for i,x in enumerate(M))):
            Z,Y,C=zip(*choices)
            out[R+(weight(Z),),Y]+=w*prod(C)
    return clean(out)


def system(a,g,c,h,B):
    n=a-int(B)
    by=defaultdict(list)
    for L in product(*(powers(h,b) for b in (n+g,)+(c,)*(a-1))):
        wt=weight(L)
        if wt==tuple(sorted(wt,reverse=True)):
            by[wt].append(L)
    total=Counter()
    for wt,words in by.items():
        z=[]; both=[]
        for L in words:
            direct=transfer(L,g,False)
            changed=transfer(L,g,B)
            raw=Counter(direct)
            for (R,M),v in changed.items():
                # The omitted edge is moved to each receiving position.
                for i in range(g):
                    Y=R[:i]+(M[0],)+R[i:-1]
                    raw[Y,(R[-1],)+M[1:]]+=v
            assert all(sum(M[0])==n and all(sum(x)==a for x in R) for R,M in raw)
            P={(0,u):v for u,v in clean(raw).items()}
            P.update({(1,u):v for u,v in column(L,1).items() if u[0]})
            z.append(P)
            both.append({**P,**{(2,u):v for u,v in column(L,2).items() if not u[0]}})
        u=rank(z)
        e=c-g-2
        threshold=any(sum(wt[1:k+1])<k*e-comb(k,2) for k in range(1,min(e,a-1)+1))
        if threshold:
            assert rank(both)==u
            assert all(sum(wt[1:k+1])>=k*(c-k)
                       for k in range(1,min(a,c//2)+1)) or u==len(words)
        total.update(columns=len(words),tested=len(words)*int(threshold),null=len(words)-u)
    print("marked n g c h",n,g,c,h,"dominant columns / under first test / total nullity",
          total["columns"],total["tested"],total["null"],flush=True)
    transfer.cache_clear()


if __name__=="__main__":
    for L,h in [((1,2,2,2),3),((1,3,3,4),3),((1,3,3,3,3),2),((2,4,4,5),2)]:
        check(L,h,1)
    for L,h in [((2,2,3),3),((3,3,4),3),((5,5,6),2),((6,6,7),2),((6,7,6,6),2)]:
        check(L,h,2)
    for B in (False,True):
        for a,g,c in [(3,1,4),(3,2,5),(4,1,5)]:
            system(a,g,c,2,B)
