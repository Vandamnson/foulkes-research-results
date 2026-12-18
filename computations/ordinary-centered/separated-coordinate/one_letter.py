"""Check the ordered powers and possible collisions in Section 8.2."""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement,permutations,product
from math import perm

def small(d,q,e,cap,lo,hi):
    interval=set(range(lo,hi+1))
    inputs=[r for r in combinations_with_replacement(range(cap+1),d)]
    # Work simultaneously at all kappa, testing assignments and their inverses.
    groups=defaultdict(set)
    counts=Counter()
    choices=0
    for r in inputs:
        avail=sorted(interval-set(r))
        for t in permutations(avail,q):
            y=tuple(sorted(r+t+(1,)*e))
            kappa=sum(r)
            par=sum(y)%2
            key=(kappa,par,y)
            groups[key].add((r,t))
            counts[r,par]+=1
            choices+=1
        assert counts[r,0]+counts[r,1]==perm(len(avail),q)
        for par in range(2):
            least=min(sum(x%2==a for x in avail) for a in range(2))
            if least>=q:assert counts[r,par]>=(least-q+1)**q
    collisions=changes=0
    for (kappa,par,y),pre in groups.items():
        assert sum(y)%2==par
        choices_y=[x for x in y if x in interval]
        assert len(pre)<=len(choices_y)**q
        # Reconstruct from the output list and a possible assignment,
        # without assuming the powers are sorted in label order.
        inverse=set()
        for t in permutations(sorted(set(choices_y)),q):
            u=list(y)
            for x in t+(1,)*e:u.remove(x)
            if set(u)&set(t) or max(u)>cap or sum(u)!=kappa:continue
            inverse.add((tuple(u),t))
        assert pre==inverse
        collisions+=len(pre)>1
        changes+=len({r for r,t in pre})>1
    assert sum(map(len,groups.values()))==choices
    return len(inputs),choices,len(groups),collisions,changes

def symmetrize():
    # Monomials: each site is (scalar degree, Y degree). Repeated scalar
    # degree one on active sites may collide with the scalar degree of a
    # pure added site. The Y degree distinguishes them.
    total=ones=0
    active=[(x,r) for x in range(7) for r in range(3) if x>=3 or r>0]
    for p in [(4,5),(5,4),(5,6)]:
        results=set()
        for v in combinations_with_replacement(active,3):
            if any(x in p for x,_ in v):continue
            for u in product(range(3),repeat=len(p)):
                tagged=tuple(zip(p,u))
                word=tuple(sorted(v+tagged+((1,0),)*2))
                assert word not in results
                results.add(word)
                assert tuple(next(y for x,y in word if x==i) for i in p)==u
                assert tuple(item for item in word if item[0] not in p and item!=(1,0))==v
                total+=1
                ones+=any(x==1 for x,_ in v)
    return total,ones

if __name__=='__main__':
    print('active ordered unused cap lo hi inputs assignments outputs repeated-outputs distinct-input-collisions')
    for args in [(3,2,2,6,3,9),(4,2,3,7,2,8),(3,3,1,6,2,9),(4,3,2,5,2,8)]:
        print(*args,*small(*args),flush=True)
    print('fixed-assignment-monomials active-with-scalar-one')
    print(*symmetrize())
