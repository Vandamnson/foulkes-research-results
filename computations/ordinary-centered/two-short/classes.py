"""Stress test the capacity argument with every eligible single replacement."""
from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement
from random import Random


def test(fam,neg,k,m,x,stats):
    if max(A.bit_count() for A in fam)==m:
        return
    sig=defaultdict(list)
    for i in range(k):
        w=tuple((A>>i)&1 for A in fam)
        if min(w)==max(w):
            return
        sig[w].append(i)
    masks=[sum(1<<i for i in C) for C in sig.values() if len(C)>=2]
    pairs=sum(x[i]!=x[j] for C in sig.values() for i,j in combinations(C,2))
    elig=raw=low=high=0
    for B in neg:
        if B.bit_count()==m:
            low+=1
        else:
            high+=1
        if any(A.bit_count()==B.bit_count() and (A^B).bit_count()==2 for A in fam):
            raw+=1
            split=[C.bit_count() for C in masks if (C&B) not in (0,C)]
            elig+=split in ([],[2,2])
    assert pairs+elig<=2*low+4*high,(x,fam,neg,pairs,elig)
    stats["supports"]+=1
    if raw>elig:
        stats["restricted"]+=1
    if pairs+raw>=2*low and high==0:
        stats["raw ties or worse"]+=1
    if high==0 and pairs+elig==2*low:
        top=[A for A in fam if A.bit_count()>m]
        assert m==1 and len(top)==1 and top[0].bit_count()==3,(x,fam)
        assert all(not A&top[0] for A in fam if A!=top[0])
        stats["ties"]+=1


def run(k,rng):
    s=Counter()
    masks=range(1,1<<k)
    for x in combinations_with_replacement(range(-2,3),k):
        cost={a:sum(v for i,v in enumerate(x) if (a>>i)&1) for a in masks}
        for m in range(1,k-2):
            levels=defaultdict(list)
            for a,w in cost.items():
                if a.bit_count()>=m and (a.bit_count()-m)%2==0:
                    levels[w].append(a)
            neg=[]
            for w,group in sorted(levels.items()):
                if len(group)>=2 and neg:
                    if k<=5:
                        fams=(F for r in range(2,len(group)+1) for F in combinations(group,r))
                    else:
                        fams=[group]+[rng.sample(group,rng.randint(2,len(group))) for _ in range(5)]
                    for fam in fams:
                        test(fam,neg,k,m,x,s)
                neg.extend(group)
    return s


if __name__=="__main__":
    rng=Random(32451)
    for k in range(4,9):
        s=run(k,rng)
        assert s["supports"]
        tie=Counter()
        test([7]+[1<<j for j in range(3,k)],[1],k,1,(-1,)+(1,)*(k-1),tie)
        assert tie["ties"]==1
        print("k",k,"exhaustive on grid" if k<=5 else "sampled",sorted(s.items()))
