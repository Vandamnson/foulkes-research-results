"""Exact ranks for successive transfers out of separate ordered donors."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'height-and-gaps'))
from transfer import polynomial,monomials,linear_deps,apply,change,rank,operators


def raise_all(key):
    donors,brackets=key
    result=Counter()
    for (tag,j,x,y),v in operators((donors[0],brackets)).items():
        if tag=='E':
            result[j,(x,)+donors[1:],y]+=v
    for i in range(1,len(donors)):
        for (tag,j,x,y),v in operators((donors[i],())).items():
            assert tag=='E' and not y
            result[j,donors[:i]+(x,)+donors[i+1:],brackets]+=v
    return dict(result)


def basis(donors,profile,lam):
    def generate(ds,wt):
        if len(ds)==1:
            for x,b in monomials(profile,wt):
                assert sum(x)==ds[0]
                yield (x,),b
        else:
            for rest,(x,) in monomials((ds[0],),wt):
                for slots,b in generate(ds[1:],rest):
                    yield (x,)+slots,b
    return list(linear_deps((key,raise_all(key)) for key in generate(donors,lam)))


def move(col,i,v,full):
    def transfer(key):
        donors,b=key
        p=polynomial((v,),0) if full else {(1,v):2}
        ans={}
        for (x,y),c in change(p,{(donors[i],b):1}).items():
            ans[donors[:i]+(x,)+donors[i+1:],y]=c
        return ans
    return apply(transfer,col)


def check(xs,peaks,tail):
    d=len(xs)
    assert len(peaks)==d+1
    lam=(sum(xs)+sum(peaks)+d-sum(tail),)+tail
    groups={}
    cols=0
    for labels in sorted(set(permutations(peaks))):
        times=labels[:d]
        ds=tuple(x+v+1 for x,v in zip(xs,times))
        src=basis(ds,(labels[-1],),lam)
        changed=[]
        for col in src:
            leading=whole=col
            for i in reversed(range(d)):
                leading=move(leading,i,times[i],False)
                whole=move(whole,i,times[i],True)
            assert not apply(raise_all,whole)
            def profile(key):
                return tuple(sorted(map(sum,key[1]),reverse=True))
            p=peaks[::-1]+(1,)*d
            assert max(map(profile,whole))==p
            assert {k:v for k,v in whole.items() if profile(k)==p}==leading
            changed.append(leading)
        assert rank(changed)==len(src)
        groups[times]=changed
        cols+=len(src)
    assert cols
    # At fixed prefix of the reversal, bound the sum of dimensions
    # for the next designation by the rank of their common span.
    dims=[cols]
    for t in range(d-1,-1,-1):
        coarse={}
        for labels,part in groups.items():
            coarse.setdefault(labels[:t],[]).append(part)
        groups={}
        for key,parts in coarse.items():
            allcols=[c for sub in parts for c in sub]
            old=sum(rank(part) for part in parts)
            new=rank(allcols)
            # Before insertion t there were 1+2*(d-t-1) brackets,
            # together with d ordered donors.
            budget=d+1+2*(d-1-t)-len(lam)
            assert old<=(budget+1)*new
            groups[key]=allcols
        dims.append(sum(map(rank,groups.values())))
    print('donors',xs,'output peaks',peaks,'shape',lam,
          'sum then successive span ranks',*dims)
    return dims

if __name__=='__main__':
    losses=0
    for peaks in ((3,5,7),(3,3,5)):
        for tail in [(),(2,),(1,1),(2,1)]:
            d=check((4,5),peaks,tail)
            losses+=d[0]>d[-1]
    for tail in [(),(1,1,1)]:
        d=check((5,6,7),(3,3,3,5),tail)
        losses+=d[0]>d[-1]
    assert losses>0
