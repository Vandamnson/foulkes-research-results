"""Enumerate alternative assignments in the coefficient test of Section 6.

The examples use a small alphabet with the same local constraints. They vary
the old sites, permit mixed old and new secondary cores, and test all
candidate satellite subsets with the required size and letter capacities.
"""
from itertools import combinations
from random import Random


def selections(items, limit):
    for n in range(limit+1):
        yield from combinations(range(len(items)),n)


def sample(rng,H,n,count):
    A = set(range(H))
    V = set(range(H, H+96))
    u = -1
    R = 2*(H+1)
    def subset(pool, d):
        return set(rng.sample(sorted(pool),d))
    # Old u sites of the secondary sizes, represented by their omissions.
    old = [subset(A|set(range(H,H+14)),R+rng.choice((2,4))) for _ in range(2)]
    O = V.intersection(set.union(*old))
    I = [subset(A|O|{u},rng.randrange(H+1)) for _ in range(n)]
    allowed = V-O-set.union(*I)
    fresh = []
    for _ in range(count):
        block = subset(allowed,R+rng.choice((2,4)))
        fresh.append(block)
        allowed -= block
    S = set().union(*fresh)
    # Give some old low sites letters also available for primary words.
    pool = set(sorted(allowed)[:20])
    oldlow = []
    edges = []
    for _ in range(3):
        z = subset(A|O|S|pool|{u},H+rng.randrange(1,6))
        oldlow.append(z)
        rest = list(z-A-O-S)
        rng.shuffle(rest)
        rest.sort(key=lambda x:x!=u)
        h = len(A-z)
        allowed -= set(rest[:h])
        if len(rest)>=h+2:
            edges.append(set(rest[h:h+2]))
    independent = set()
    for x in sorted(allowed):
        if all(not e<=(independent|{x}) for e in edges):
            independent.add(x)
    C = []
    for i in range(n):
        block = set(sorted(independent)[:H-len(I[i])+2])
        C.append(block)
        independent -= block
    primary = set.union(*C)
    shown = [(a|b|(S if i==0 else set())) for i,(a,b) in enumerate(zip(I,C))]
    assert len({frozenset(z) for z in shown})==n
    assert all(z not in oldlow for z in shown)
    allcores = fresh+old
    low = shown+oldlow
    accepted = attempted = oldused = 0
    for core in selections(allcores,count):
        omit = [allcores[i] for i in core]
        if any(z&A for z in omit):
            continue  # Would decrease the old A omission count.
        tags = primary.union(*omit)
        if len(tags)!=len(primary)+sum(map(len,omit)):
            continue
        for idx in selections(low,n):
            attempted += 1
            oldused += int(any(i>=count for i in core))
            slots = [low[i] for i in idx]
            # Necessary conditions even for arbitrary candidate marker sizes.
            if not tags<=set().union(*slots):
                continue
            if any(len(z-tags)>H for z in slots):
                continue
            if sum(len(z)-H for z in slots)>len(tags):
                continue
            assert core==tuple(range(count)) and idx==tuple(range(n))
            assert all(sum(x in z for z in slots)==1 for x in tags)
            assert [z-tags for z in slots]==I
            accepted += 1
    assert accepted==1
    return attempted,oldused


if __name__=="__main__":
    rng = Random(6785)
    trials = cases = swaps = 0
    for h in (1,2,3):
        for j in (2,3,4):
            for count in range(4):
                for _ in range(80):
                    tested,with_old = sample(rng,h,j,count)
                    cases += tested
                    swaps += with_old
                    trials += 1
    print("Readings with unique recovery",trials)
    print("Candidate assignments, including use of old secondary sites",cases,swaps)
