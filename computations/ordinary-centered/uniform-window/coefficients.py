"""Scalar congruences and constructive vertical strips in the exterior sector."""
from math import comb


def partitions(m, k, top):
    if k == 1:
        if m <= top:
            yield (m,)
        return
    for x in range((m+k-1)//k, min(m,top)+1):
        for rest in partitions(m-x,k-1,x):
            yield (x,)+rest


def check(k,i,rho,u):
    m, d = sum(rho), comb(k,i)
    v0 = k*(m+1)
    v = v0+(-u-v0)%d
    assert (v+u)%d == (i*v-m)%k == 0
    shift = (i*v-m)//k
    target = tuple(x+shift for x in rho)
    assert 0 <= target[-1] and target[0] <= v and sum(target) == i*v
    slots = [[] for _ in range(v)]
    c = 0
    for j,x in enumerate(target):
        for _ in range(x):
            slots[c%v].append(j)
            c += 1
    state = [0]*k
    old = state.copy()
    for slot in slots:
        assert len(slot) == len(set(slot)) == i
        for j in slot:
            state[j] += 1
        new = sorted(state,reverse=True)
        assert all(x-y in (0,1) for x,y in zip(new,old))
        old = new
    assert tuple(old) == target


if __name__ == "__main__":
    total = 0
    for k in range(3,9):
        for i in (1,2):
            for m in range(13):
                residues = [u for u in range(comb(k,i)) if (i*u+m)%k == 0]
                for rho in partitions(m,k,m):
                    for u in residues:
                        check(k,i,rho,u)
                        total += 1
    print("exterior embeddings and retractions by type occurrence", total)
    print("row dimensions 3 through 8, exterior degrees 1 and 2, coefficient sizes 0 through 12")
