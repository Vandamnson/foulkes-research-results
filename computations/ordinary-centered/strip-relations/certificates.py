"""Independent checks of the path inequalities and the lower-bound cut formula."""
from collections import Counter
from itertools import product
from tableaux import (paths, previous, pivots, bad, steps, pair_cap, excess,
                      mult, partitions)
from bounds import network, lower, upper
from order import examine


def missed(a,w):
    minus = pivots(a,w,3,True)
    plus = pivots(a,w,3,False)
    pos,neg = [],[]
    for m,n,x in paths(a,w,3):
        left = bad(w,m,n)
        if left==bad(m,n,x) and (m,n,x) not in (minus if left else plus):
            (neg if left else pos).append((m,n,x))
    return pos,neg


def match(pos,neg):
    # Construct a matching using alternating paths, independent of the flow code.
    assert len(pos)==len(neg)
    used = {}
    def insert(p,seen):
        m,n,x = p
        for q in pos:
            u,v,z = q
            if q not in seen and u<=m and v<=n and z==x:
                seen.add(q)
                if q not in used or insert(used[q],seen):
                    used[q] = p
                    return True
        return False
    assert all(insert(p,set()) for p in neg)
    assert len(used)==len(neg)
    return used


def formula(a,b,w):
    pos,neg = missed(a,w)
    mat = match(pos,neg)
    budget = Counter()
    for m,n,x in pos:
        budget[m,n] += steps('X',a,b-2,n)[x]
    bound = target = 0
    for m,n in paths(a,w,2):
        if bad(w,m,n):
            target -= excess('Y',a,b-1,m,n)
        else:
            bound += steps('X',a,b-1,m)[n]-max(0,budget[m,n]-excess('X',a,b-1,m,n))
            target += steps('Y',a,b-1,m)[n]
    for m,n,x in neg:
        target -= steps('Y',a,b-2,n)[x]
    assert bound==sum(upper('X',a,b,w,3).values())
    edges,top = network(a,b,w,3)
    assert target==sum(top.values())-sum(hi for i,j,lo,hi in edges if i=='start')
    assert bound>=mult('X',a,b,w)
    assert target<=lower(edges,top)<=mult('Y',a,b,w)
    return bound,target,len(mat)


def cuts(a,b,w,k):
    # Build another directed graph directly from the path rules. Count all
    # cuts after throwing away isolated nodes of capacity zero.
    arcs = []
    sizes = {}
    for r in range(1,k+1):
        for p in pivots(a,w,r,True):
            m = p[-1]
            val = mult('Y',a,b-r,m)
            if not val:
                continue
            if r>1:
                val -= steps('Y',a,b-r+1,p[-2])[m]
            if r<k:
                val -= sum(steps('Y',a,b-r,m)[x] for x in previous(a,m)
                           if p+(x,) in pivots(a,w,r+1,True))
            assert val>=0
            if val:
                sizes[p] = val
                u,v = (('s',p) if r%2==0 else (p,'z' if r==1 else 's'))
                lo = val if r>1 and (r<k or k==b) else 0
                arcs.append((u,v,lo,val))
    for q in sizes:
        r = len(q)+1
        if r>k:
            continue
        for x,quota in steps('Y',a,b-r+1,q[-1]).items():
            if q+(x,) in pivots(a,w,r,True):
                continue
            sources = [p for p in sizes if len(p)==r and p[:-1]>=q and p[-1]>=x]
            if not sources:
                continue
            g = ('position',q,x)
            pairs = [(g,q)]+[(p,g) for p in sources]
            for u,v in pairs:
                if r%2==1:
                    u,v = v,u
                arcs.append((u,v,0,quota))
    nodes = list({v for arc in arcs for v in arc[:2]}-{'s','z'})
    assert len(nodes)<=20
    cut = lambda S: sum(hi for u,v,lo,hi in arcs if u in S and v not in S)-sum(
        lo for u,v,lo,hi in arcs if v in S and u not in S)
    opt = min(cut({'s'}|{u for u,t in zip(nodes,bits) if t})
              for bits in product(range(2),repeat=len(nodes)))
    edges,top = network(a,b,w,k)
    assert opt==sum(top.values())-lower(edges,top)
    return 2**len(nodes),opt,cut({'s'})


if __name__=='__main__':
    print('a b h labels paired-triples')
    for a,b,h in [(2,3,3),(3,4,3),(3,4,4),(4,4,3),(4,5,3)]:
        rows = [formula(a,b,w) for w in partitions(a*b,h) if len(w)==h and b>a]
        if b==a:
            rows = [(None,None,len(match(*missed(a,w)))) for w in partitions(a*b,h)
                    if len(w)==h]
        print(a,b,h,len(rows),sum(t[2] for t in rows))
    print('a b lambda depth cuts minimum source-only')
    for a,b,w,k in [(4,5,(13,6,1),3),(3,5,(8,6,1),3),(3,4,(6,4,2),3),
                    (3,4,(6,4,2),4),(3,4,(7,4,1),4),(4,5,(12,8),4),
                    (3,5,(9,4,2),4)]:
        print(a,b,w,k,*cuts(a,b,w,k))
    for a,b,w in [(4,5,(13,6,1)),(3,5,(8,6,1))]:
        pos,neg = missed(a,w)
        assert len(pos)==len(neg)==1
        p,q = pos[0],neg[0]
        print(w,'positive',p,'input weight',steps('X',a,b-2,p[1])[p[2]])
        print(w,'negative',q,'output weight',steps('Y',a,b-2,q[1])[q[2]])
        U,low,_ = formula(a,b,w)
        U = min(U,*examine(a,b,w))
        source_only = cuts(a,b,w,3)[2]
        cap = sum(pair_cap('Y',a,b,w,m) for m in previous(a,w))
        print('certificate',U,'+',source_only,'<=',cap)
        assert U+source_only<=cap
