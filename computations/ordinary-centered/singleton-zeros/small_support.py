"""Enumerate all lists on small supports and all receivers."""
from collections import Counter
from stars import outputs


def lists(total, s, cap):
    if not s:
        if not total:
            yield ()
        return
    for x in range(min(cap,total-s+1),(total+s-1)//s-1,-1):
        for p in lists(total-x,s-1,x):
            yield (x,)+p


def make(v, a):
    s = len(v)
    k = sum(v)
    h = sum(x >= 2 for x in v)
    t = [0]*s
    edges = []

    def join(i,j):
        assert i != j
        edges.append((i,j))
        if i < s:
            t[i] += 1
        if j < s:
            t[j] += 1

    for _ in range(2):
        join(0,1)
    for i in range(2,s):
        j = next(j for j in range(min(i,h)) if t[j] < v[j])
        join(i,j)
    assert all(t[j] <= v[j] for j in range(h))
    # Reserve one leaf at each repeated label.
    nxt = s
    for j in range(h):
        join(j,nxt)
        nxt += 1
    for _ in range(3):
        j = next(j for j in range(s) if t[j] <= v[j])
        join(j,a)
    for j in range(s):
        while t[j] <= v[j]:
            join(j,nxt)
            nxt += 1
    assert all(t[j] == v[j]+1 for j in range(s))
    assert len(edges) == k and nxt == k-3 <= a
    return edges


def run():
    profiles = 0
    stats = Counter()
    for s in range(2,7):
        for v in lists(18,s,18):
            h = sum(x >= 2 for x in v)
            profiles += 1
            for a in (18,19,22):
                edges = make(v,a)
                wins = 0
                for r, w, J, mult in outputs(edges,a+1):
                    if sum(x >= 2 for x in w.values()) > h:
                        stats["more repeated"] += mult
                        continue
                    if (sum(x >= 2 for x in w.values()) == h and
                            sum(x > 0 for x in w.values()) > s):
                        stats["more occupied"] += mult
                        continue
                    assert r == a
                    assert tuple(w[j] for j in range(a)) == v+(0,)*(a-s)
                    assert J == set(range(15,a))
                    wins += mult
                assert wins == 2
                stats["surviving"] += wins
    print("profiles",profiles,"trials",3*profiles)
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    run()
