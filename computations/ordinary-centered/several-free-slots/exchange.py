"""Check the degree accounting in the two selections of slots."""
from random import Random
assert __debug__


def bound(m,p,q):
    return m*(m+1)-p*(p+1)+q


def inequalities(m,g):
    num=0
    for p in range(m+1):
        for q in range(p*p+1):
            B=bound(m,p,q)
            assert min(p,q)+m-p<=B<=m*(m+1)
            for j in range(min(m-p,g)+1):
                s=p+j
                for u in range(s*j+1):
                    for v in range(min((m-s)*(g-j),q+u)+1):
                        # The ordinary slots together may supply the whole remainder.
                        for w in range(q+u-v+1):
                            qp=q+u-v-w
                            assert 0<=qp<=s*s
                            if j+v+w:
                                assert s>p or qp<q
                                assert B-bound(m,s,qp)>=j+v+w
                            else:
                                assert not u and qp==q
                            num+=1
    return num


def assignments(a,m,g,seed,trials):
    rng=Random(seed)
    # Ordered low outputs, pure outputs, then prescribed outside outputs.
    used=0
    for _ in range(trials):
        p=rng.randint(0,m)
        inside=p+g
        low=[0]*p
        if p:
            for _ in range(rng.randint(0,p*p)):
                low[rng.randrange(p)]+=1
        q=sum(low)
        B=bound(m,p,q)
        R=low+[0]*g+[rng.randint(0,a-B) for _ in range(m-p)]
        pure_slots=sum(r==0 for r in R)
        assert a>=max(R) and pure_slots>=m+g-B
        olds=rng.sample(range(m+g),m)
        I=[i for i,o in enumerate(olds) if o<inside]
        marked=[R[i] for i in olds]
        j=u=v=w=cost=0
        for o in range(m+g):
            if o in olds:
                continue
            if o>=inside:
                j+=1
            selected=rng.sample(range(a),R[o])
            cost+=any(x>=m for x in selected)
            for i in selected:
                if i>=m:
                    w+=int(o<inside)
                else:
                    marked[i]+=1
                    u+=int(i in I and o>=inside)
                    v+=int(i not in I and o<inside)
        s=len(I)
        qp=sum(marked[i] for i in I)
        assert s==p+j and qp==q+u-v-w<=s*s
        assert cost<=j+w
        if j+v+w:
            assert cost+bound(m,s,qp)<=B
            assert all(marked[i]<=a-bound(m,s,qp) for i in range(m) if i not in I)
            used+=1
        else:
            assert cost==0 and all(marked[i]==R[o] for i,o in enumerate(olds) if o>=inside)
    return used


def separation():
    # Test the first selection directly, using all small weight lists.
    from itertools import combinations_with_replacement
    cases=0
    for a in range(4,8):
        for r in combinations_with_replacement(range(2*a+1),a):
            m=max(i for i in range(a+1) if sum(r[:i])<=i*i)
            # Only consider inputs where a strictly larger qualifying block
            # is ruled out, up to the prescribed number of exchanges.
            for g in range(1,min(3,a-m)+1):
                if any(sum(r[:s])<=s*s for s in range(m+1,m+g+1)):
                    continue
                for j in range(1,g+1):
                    assert sum(r[:m+j])>sum(r[:m])+j*(m+j)
                cases+=1
    return cases


if __name__=="__main__":
    print("small profiles and gaps",separation())
    for m,g in [(1,2),(2,3),(3,6),(4,2),(5,9),(7,12),(9,4)]:
        n=inequalities(m,g)
        e=assignments(2*m*(m+1)+4,m,g,2000+m,10000)
        print("m g",m,g,"count tuples",n,"earlier terms of 10000",e,flush=True)
