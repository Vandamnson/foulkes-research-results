"""Construct the three selections and remaining slots, including explicit cyclic placements."""
from collections import Counter
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'missing-columns'))
from splits import cutoff
assert __debug__


def sample(items,q,e,extra):
    d=q+1
    M=sum(t for s,t in items)
    U=cutoff(M)
    assert len(items)>=4*d*d and d<=U and e<=U
    assert all(0<=s<=t and 2<=t<U for s,t in items)
    degree=lambda a:q+a[1]-a[0]
    total=sum(map(degree,items))+e
    N=64*d*d*U+extra
    while (total+q*N)%(2*d):
        N+=1
        assert N<=64*d*d*U+extra+2*d
    rest=items
    weight=N1=0
    for rep in range(3):
        pool,rest=rest[:q*d+q-1],rest[q*d+q-1:]
        chosen=[]
        while len(pool)>=q:
            prefix={0:0}
            z=0
            for i,a in enumerate(pool[:q],1):
                z=(z+degree(a))%q
                if z in prefix:
                    j=prefix[z]
                    chosen.extend(pool[j:i])
                    del pool[j:i]
                    break
                prefix[z]=i
            else: raise AssertionError
        R1,r=divmod(sum(map(degree,chosen)),q)
        assert r==0 and R1>=2*d
        cost=(2*d-1)*R1
        assert cost<=8*d*d*U and cost==(2*d-1)*(R1-2*d)+2*d*(2*d-1)
        assert sum(degree(a)-2*(i<q*d) for i,a in enumerate(chosen))==q*(R1-2*d)
        assert 2*q*R1==2*q+2*q*(R1-2*d)+2*q*(2*d-1)
        assert len(chosen)>=q*d
        rest+=pool
        weight+=2*q*R1
        N1+=cost
    assert N1<=24*d*d*U and len(rest)>=d*d+6
    slots=[]
    kept=0
    assert 2*len(set(items))<=U
    for a,count in sorted(Counter(rest).items()):
        groups,r=divmod(count,2*d)
        hold=min(2-kept,groups)
        kept+=hold
        slots.extend([degree(a)]*(r+2*d*hold))
        weight+=2*degree(a)*(groups-hold)
    assert len(slots)<=2*d*U
    S=sum(slots)+e
    N0=N-N1
    assert (S+q*N0)%(2*d)==0
    counts=[p-p%2 for p in slots]
    E=sum(counts)
    assert E>=2*d*q
    drop=(E-S-q*N0)%(2*d*q)
    todo=drop
    for i,v in enumerate(counts):
        take=min(v,todo)
        counts[i]-=take
        todo-=take
    Q=sum(counts)
    assert not todo and Q%(2*d)==0 and Q==E-drop
    B=2*d*q*((2*U+q*q-1)//(q*q))
    qp=q-q%2
    J,r=divmod(Q+B*qp,2*d)
    assert not r and J>=U and B<=4*d*U
    # Ordinary slots are distinct, tags in a run all receive one color.
    # Iterate each entry, checking that no color repeats in a determinant.
    last=[-1]*J
    sizes=[0]*J
    i=0
    for slot,v in enumerate(counts+[qp*(B//d)]*d):
        assert v%2==0
        for _ in range(v//2):
            assert last[i]<slot
            last[i]=slot
            sizes[i]+=1
            i=(i+1)%J
    assert i==0 and set(sizes)=={d}
    R,r=divmod(S-Q+B*(q-qp),q)
    forced=(B//d)*(q-qp)
    assert r==0 and forced%q==0 and d*forced<=R*q
    assert S-Q<=5*d*U and R<=14*U
    N2=B+(2*d-1)*R
    assert N2<=32*d*U and N0>=N2 and (N0-N2)%(2*d)==0
    weight+=2*J+2*q*R+2*q*((N0-N2)//(2*d))
    assert weight%2==0 and weight*d==total+q*N
    return drop,J,kept


if __name__=="__main__":
    rng=Random(603518)
    for q in range(2,13):
        d=q+1
        results=[]
        for i in range(24):
            n=rng.randrange(4*d*d,9*d*d)
            t=[rng.randint(2,[2,4,15,90][i%4]) for _ in range(n)]
            if i%3==1: t[0]=2500
            if max(t)>=cutoff(sum(t)): t[0]=cutoff(sum(t)-t[0])-1
            items=[(rng.randint(0,x) if i%6 else x,x) for x in t]
            e=rng.randrange(13*q)
            if q%2==0: e+=(sum(y-x for x,y in items)+e)%2
            results.append(sample(items,q,e,rng.randrange(2*d)))
        print('q',q,'lists',len(results),'distinct reductions',len(set(r[0] for r in results)),
              'largest J',max(r[1] for r in results),'held groups',sorted(set(r[2] for r in results)))
