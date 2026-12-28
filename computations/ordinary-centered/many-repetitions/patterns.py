"""Realize the bounded-matching construction and enumerate surviving choices."""
from collections import Counter
from itertools import combinations_with_replacement, product
from random import Random

assert __debug__


def construct(profile, m, p, rng, extra=2):
    # Each noncenter repeated vertex has its indicated number of
    # edges to centers and its indicated number of outside leaves.
    h = len(profile)
    P = set(range(p))
    R = set(range(p,p+h))
    u = p+h
    nxt = u+1
    marks = set(R)
    paired = []
    q = sum(x+y for x,y in profile)
    d = sum(y for x,y in profile)+m
    B = d+h+3-q
    V = {i: sum(profile[i-p]) for i in R}

    def label():
        nonlocal nxt
        nxt += 1
        return nxt-1

    edges = []
    reserve = []
    requests = []
    for i in sorted(R):
        x,y = profile[i-p]
        c = rng.randrange(p)
        j = label()
        marks.add(j)
        paired.append((i,j))
        if x:
            edges.extend([(c,i,j)]*2)
            x -= 1
        else:
            a = label()
            requests.append(a)
            edges.extend([(i,j,c),(i,j,a)])
            y -= 1
        reserve.extend((rng.randrange(p),i) for _ in range(x))
        for _ in range(y):
            v,w = label(),label()
            marks.update((v,w))
            edges.extend([(i,v,w),(rng.randrange(p),v,w)])
    for _ in range(m):
        x,y,z = label(),label(),label()
        requests.append(x)
        marks.update((y,z))
        edges.extend([(x,y,z),(rng.randrange(p),y,z)])
    requests.extend([u]*3)
    assert len(requests)-len(reserve) == B
    rng.shuffle(requests)
    while reserve:
        x = requests.pop() if requests else label()
        if x != u:
            marks.add(x)
        edges.append(reserve.pop()+(x,))
    for x in requests:
        if x == u:
            edges.append((rng.randrange(p),u,label()))
    for c in sorted(P):
        for _ in range(extra):
            s,t = label(),label()
            marks.update((s,t))
            edges.extend([(c,s,t)]*2)
    deg = Counter(j for e in edges for j in e)
    assert all(len(set(e))==3 and len(set(e) & P)<=1 for e in edges)
    assert len(marks) == len(edges)-3 and deg[u] == 3
    assert all(deg[i]==V[i]+1 for i in R)
    assert all(deg[j]==2 and all(i in e for e in edges if j in e) for i,j in paired)
    assert sum(e[0] not in P and not set(e)&P for e in edges) == d
    assert sum(deg[j] == 1 and j in marks for j in deg) == max(0,-B)
    assert sum(deg[j] == 1 and j not in marks for j in deg) == max(0,B)
    assert all(deg[j]==2 for j in deg if j not in P|R|{u} and deg[j]!=1)
    # Enough untouched center pairs reject a center receiver for the test
    # range where h+p is the allowed number of repeated vertices.
    assert 2*extra > h+p
    return edges,u,P,R,marks,deg,B,d,q


def approved(edges,u,P,R,marks,deg,B,d,q):
    forced = {x for x in deg if x not in P and deg[x] >= 3}
    assert forced == R|{u}
    patterns = 0
    for r in sorted(set(deg)-P | {-1}):
        # The extra label -1 tests a receiver outside the active set.
        if len(forced-{r}) > len(R):
            continue
        if r in R:
            assert any(deg[y] == 2 and all(r in e for e in edges if y in e)
                       for y in deg if y not in P)
            continue
        assert r == u
        # Maximal d rules out every choice of a center. Maximal h forces
        # degree-two labels to be chosen. Enumerate the other choices and
        # apply the q condition when B is positive.
        need = {j for j in deg if j not in P and deg[j] == 2}
        if B>0:
            need |= R
        states = Counter({frozenset(): 1})
        future = Counter(j for e in edges if r not in e for j in e)
        for e in edges:
            if r in e:
                continue
            future.subtract(e)
            due = {j for j in e if j in need and not future[j]}
            tmp = Counter()
            for occ,c in states.items():
                for x in e:
                    if x not in P and x not in occ and due <= occ|{x}:
                        tmp[occ|{x}] += c
            states = tmp
        assert set(states) == {frozenset(marks)}
        assert sum(deg[i]-int(i in marks) for i in R)==q
        assert sum(not (set(e)&P) for e in edges)==d
        patterns = len(states)
    assert patterns == 1


def run():
    roles = [(0,2),(0,3),(1,1),(1,2),(2,0),(2,2),(3,0),(5,2)]
    rng = Random(209)
    totals = Counter()
    for h in range(4):
        for pat in combinations_with_replacement(roles,h):
            for p,m in product((2,3),range(4)):
                args = construct(pat,m,p,rng,extra=4)
                approved(*args)
                B = args[6]
                totals["short" if B<0 else "equal" if not B else "extra"] += 1
    print("request balance",dict(sorted(totals.items())),"trials",sum(totals.values()))


if __name__ == "__main__":
    run()
