"""Exhaustive small cycles, avoidance counts and balanced completion certificates."""
from itertools import combinations,permutations
from collections import Counter
assert __debug__


def representatives(rows,blocked):
    owner={}
    def find(i,seen):
        for v in rows[i]:
            if v not in blocked and v not in seen:
                seen.add(v)
                if v not in owner or find(owner[v],seen):
                    owner[v]=i
                    return True
        return False
    return all(find(i,set()) for i in range(len(rows)))


def small():
    # One vertex has two extra slots, its neighbor one. The minimum support
    # size is 3l and the largest 3l+2, for l=3.
    g=6
    sizes=[5,4,3,3,3,3]+[3]*g
    blocks=[set(range(sum(sizes[:i]),sum(sizes[:i+1]))) for i in range(2*g)]
    rows=[blocks[i]|blocks[g+(i-1)%g]|blocks[g+i] for i in range(g)]
    order=[p for p in permutations(range(g)) if all(
        len(rows[i]&rows[j])==len(rows[p[i]]&rows[p[j]]) for i,j in combinations(range(g),2))
        and all(len(rows[i])==len(rows[p[i]]) for i in range(g))]
    assert order==[tuple(range(g))]
    # For every forbidden set of size at most max |D|, only singleton
    # lists can violate Hall. Adjacent pairs have union at least 15.
    worst=min(len(set.union(*family))-len(family)-max(map(len,rows))
              for count in range(2,g+1) for family in combinations(rows,count))
    assert worst>=0
    count=0
    for row in rows:
        for i in row:
            for j in range(sum(sizes)):
                S=(row-{i})|{j}
                assert representatives(rows,S)==(not any(D<=S for D in rows))
                count+=1
    print("cycle: permutations, survivors, minimum Hall slack, neighborhoods",720,len(order),worst,count)


def fill(b,L,T):
    # Each test needs one reservation per sampling list. Build full flow
    # by augmenting alternating paths under arbitrary relabeling.
    lists=[set(range(i,b,L)) for i in range(L)]
    earlier=list(range(0,b,3))
    sizes=[L+1+(i*13)%(b//2-L) for i in range(T)]
    total=sum(sizes)+len(earlier)
    lower,rem=divmod(total,b)
    w=[lower+(i<rem) for i in range(b)]
    A=total/b
    assert lower>=1000
    for step in (1,3,7):
        pi=[(i*step+5)%b for i in range(b)]
        assert len(set(pi))==b
        reserved=[{pi[i+L*(j%(b//L))] for i in range(L)} for j in range(T)]
        assert all(len(row)==L and all(row & {pi[i] for i in I} for I in lists)
                   for row in reserved)
        before={pi[i] for i in earlier}
        used=Counter(v for row in reserved for v in row)
        demand=[w[i]-used[i]-(i in before) for i in range(b)]
        assert all(c>=.76*A and c+used[i]<=1.01*A and used[i]<=.22*A
                   for i,c in enumerate(demand))
        edges=[set() for _ in sizes]
        back=[set() for _ in range(b)]
        def augment(j,seen):
            candidates=sorted((v for v in range(b)
                               if v not in seen|reserved[j]|edges[j]),
                              key=lambda v:len(back[v])-demand[v])
            for v in candidates:
                if v in seen:
                    continue
                seen.add(v)
                if len(back[v])<demand[v]:
                    back[v].add(j)
                    edges[j].add(v)
                    return True
                for old in sorted(back[v]):
                    if augment(old,seen):
                        edges[old].remove(v)
                        back[v].remove(old)
                        back[v].add(j)
                        edges[j].add(v)
                        return True
            return False
        for j,n in enumerate(sizes):
            for _ in range(n-L):
                assert augment(j,set())
        assert all(len(R|E)==n for R,E,n in zip(reserved,edges,sizes))
        after=Counter(v for row in edges for v in row)+used+Counter(before)
        assert all(after[v]==w[v] for v in range(b))
    print("padding: slots, reserved per test, tests, total, common degrees",b,L,T,total,sorted(set(w)))


if __name__=="__main__":
    small()
    fill(32,2,3500)
    fill(40,2,3600)
