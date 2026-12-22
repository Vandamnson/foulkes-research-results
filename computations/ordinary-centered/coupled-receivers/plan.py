"""Augmented donor lists for coupled transfers. All indices start at zero."""
from collections import Counter
from itertools import product
from orders import order

assert __debug__


def rows(k, M):
    h = k//2-1
    P,Q,W = [list(range(t*M, (t+1)*M)) for t in range(3)]
    out = []
    for v in range(k):
        second = v > 0 and (v+k) % 2 == 1
        j = v if v <= h else v-h
        a,b = (P,Q) if v <= h else (Q,W)
        assert 0 <= k-2*j+second <= M and 2*j <= M
        row = a[:k-2*j+second] + b[:2*j]
        if second:
            i = out[-1][2]
            p = row[-1]
            prefix = [x for x in row if x not in (i,p)]
            out.append((row,prefix,i,p))
        else:
            i = row[-2] if v==0 and k%2==0 else row[-1]
            out.append((row,[x for x in row if x!=i],i,None))
    return out


def actual(rs, bits):
    choices = iter(bits)
    out = []
    for row, prefix, i, p in rs:
        if p is None:
            out.append(tuple(row))
        else:
            out.append(tuple(prefix)+(i if next(choices) else p,))
    return out


def test(k):
    M = order(k)
    rs = rows(k,M)
    uses = Counter()
    for v,(row, prefix, i, p) in enumerate(rs):
        second = p is not None
        assert len(row) == len(set(row)) == k+second
        assert len(prefix) == k-1 and set(prefix) <= set(row)
        assert set(row)-set(prefix) == ({i,p} if second else {i})
        assert not uses[p if second else i]
        if second:
            assert uses[i] == 1
            assert p not in rs[v-1][0]
        for pos,x in enumerate(prefix):
            assert uses[x] <= k-2-pos, (k,v,pos,x,uses[x])
        # Charge both possible last donors against every later prefix.
        uses.update(row)
    # Cross-pair triangularity, even when several rows omit a used label.
    for v,(row,prefix,i,p) in enumerate(rs):
        if p is not None:
            for prev,_,_,_ in rs[:v-1]:
                assert i not in prev and p not in prev
        for start in range(0,3*M,M):
            b = [x for x in row if start <= x < start+M]
            assert b == list(range(start,start+len(b)))
    j = (k+1)//2
    l = j-1
    q = k+k%2+4
    assert 3*M >= 3*j
    assert 3*M+k >= 2*k+4*l-1
    assert 3*M-q >= 3*l
    assert 3*M >= k+k%2 + q
    assert 3*M+k-1 <= (30*k+6)//7
    if k <= 25:
        print("gap",k,"M",M,"pairs needed",j,"max support",l,
              "height",3*M,"last part",3*M+1,"one condition",3*M+k-1)
    return k*(k-1)


def explicit(k):
    M = order(k)
    rs = rows(k,M)
    for bitstring in product((0,1),repeat=k//2):
        rr = actual(rs,bitstring)
        prev = Counter()
        for v,(active,(row,prefix,i,p)) in enumerate(zip(rr,rs)):
            assert len(active) == len(set(active)) == k
            assert set(prefix) < set(active)
            assert all(k-1-prev[x] > pos for pos,x in enumerate(prefix))
            if p is not None:
                assert prev[p] == 0 and prev[i] == 1
                used = set(prev)|set(active)
                assert len(used) + k-1-v <= 3*M
            prev.update(active)
        assert max(prev.values()) <= k-1
    return 2**(k//2)


if __name__ == "__main__":
    total = sum(test(k) for k in range(4,301))
    count = sum(explicit(k) for k in range(4,19))
    print("gaps 4..300, strict steps checked",total)
    print("gaps 4..18, individual patterns",count)
