"""Integer rank certificates from smaller-degree products and skew tableaux."""
from collections import Counter, defaultdict, deque
from tableaux import pivots, previous, mult, steps, partitions, pair_cap


def upper(side,a,b,lam,k):
    """Upper bound by symmetric paths through depth k. No level b ranks."""
    assert 2<=k<=b and (side=='Y' or b>a)
    def extend(p):
        v = p[-1]
        n = b-len(p)
        if p not in pivots(a,lam,len(p),False):
            return 0
        prior = steps(side,a,n+1,p[-2])[v]
        if not prior or not n or len(p)==k:
            return prior
        s = steps(side,a,n,v)
        new = mult(side,a,n,v)-sum(s.values())
        return min(prior,new+sum(extend(p+(x,)) for x in s))
    ans = Counter()
    for v in previous(a,lam):
        # b-1 >= a, so all degree b-1 input copies are generated.
        for x in steps(side,a,b-1,v):
            ans[v] += extend((v,x))
    return ans


def feasible(edges):
    """Feasibility for a circulation with integer lower and upper bounds."""
    caps = defaultdict(Counter)
    supply = Counter()
    for u,v,lo,hi in edges:
        if lo>hi:
            return False
        caps[u][v] += hi-lo
        supply[v] += lo
        supply[u] -= lo
    source,sink = object(),object()
    need = 0
    for v,c in supply.items():
        if c>0:
            caps[source][v] += c
            need += c
        if c<0:
            caps[v][sink] -= c
    while need:
        parent = {source:None}
        q = deque([source])
        while q and sink not in parent:
            v = q.popleft()
            for w,c in caps[v].items():
                if c and w not in parent:
                    parent[w] = v
                    q.append(w)
        if sink not in parent:
            return False
        v,delta = sink,need
        while v!=source:
            u = parent[v]
            delta = min(delta,caps[u][v])
            v = u
        v = sink
        while v!=source:
            u = parent[v]
            caps[u][v] -= delta
            caps[v][u] += delta
            v = u
        need -= delta
    return True


def network(a,b,lam,k,coordinate=True):
    """Network for alternating paths. Retain constraints through level k.
    At level k any further incoming edges may be replaced by slack.
    """
    assert 2<=k<=b
    # Keep only paths ending at a type present in the remaining polynomial ring.
    neg = {r:sorted(p for p in pivots(a,lam,r,True)
                    if mult('Y',a,b-r,p[-1])) for r in range(1,k+1)}
    incoming = {}
    cap = Counter()
    for r in range(1,k+1):
        for p in neg[r]:
            v = p[-1]
            n = b-r
            t = steps('Y',a,n+1,p[-2])[v] if r>=2 else 0
            S = steps('Y',a,n,v)
            val = mult('Y',a,n,v)-t
            if n and r<k:
                alt = pivots(a,lam,r+1,True)
                val -= sum(c for x,c in S.items() if p+(x,) in alt)
                incoming[p] = {x:c for x,c in S.items() if p+(x,) not in alt}
            assert val>=0
            cap[p] = val
    top = Counter({p[0]:cap[p] for p in neg[1]})
    total = sum(cap.values())
    edges = [('finish','start',0,total)]
    for r in range(2,k+1):
        for p in neg[r]:
            t = cap[p]
            if not t:
                continue
            low = t if r<k or k==b else 0
            edges.append(('start',p,low,t) if r%2==0 else (p,'finish',low,t))
        for q in neg[r-1]:
            if not cap[q]:
                continue
            for x,c in incoming[q].items():
                slot = ('slot',q,x)
                edges.append((slot,q,0,c) if r%2==0 else (q,slot,0,c))
                for p in neg[r]:
                    if not cap[p] or q>p[:-1] or (coordinate and x>p[-1]):
                        continue
                    edges.append((p,slot,0,c) if r%2==0 else (slot,p,0,c))
    # End-level paths aggregate through bottom, with capacity top[mu].
    return edges,top


def impose(edges,top,losses=None,at=None,amount=0):
    extended = list(edges)
    for mu,c in top.items():
        lo,hi = 0,c
        if losses is not None:
            lo = hi = losses[mu]
            assert 0<=lo<=c
        elif at==mu:
            lo = amount
        extended.append(((mu,),'bottom',lo,hi))
    extended.append(('bottom','finish',amount if at is None else 0,sum(top.values())))
    return feasible(extended)


def lower(edges,top,at=None):
    limit = sum(top.values()) if at is None else top[at]
    lo,hi = 0,limit+1
    while lo+1<hi:
        mid = (lo+hi)//2
        if impose(edges,top,at=at,amount=mid):
            lo = mid
        else:
            hi = mid
    return limit-lo


def check(a,b,lam,k):
    # The bounds are formed before any direct calculation in grade b.
    edges,top = network(a,b,lam,k)
    assert impose(edges,top)
    low = lower(edges,top)
    up = upper('X',a,b,lam,k)
    individual = Counter({m:lower(edges,top,m) for m in top})
    total_up = sum(up.values())
    X,Y = (steps(s,a,b,lam) for s in 'XY')
    diffs = Counter({m:top[m]-Y[m] for m in previous(a,lam)})
    assert all(v>=0 for v in diffs.values())
    assert impose(edges,top,losses=diffs)
    assert low<=sum(Y.values())
    if k==b:
        assert low==sum(Y.values())
    for m in previous(a,lam):
        assert X[m]<=up[m] and Y[m]>=individual[m]
        assert top[m]==pair_cap('Y',a,b,lam,m)
        assert up[m]<=pair_cap('X',a,b,lam,m)
    return total_up,low,sum(X.values()),sum(Y.values()),sum(top.values()),sum(individual.values())


if __name__=='__main__':
    print('a b h  labels  sum_upper sum_lower  X Y  pair_Y sum_individual')
    for a,b,h in [(2,3,2),(3,4,2),(4,5,2),(3,4,3),(3,5,3),(3,6,3),(4,5,3)]:
        rows = [check(a,b,w,3) for w in partitions(a*b,h) if len(w)==h]
        print(a,b,h,len(rows),*map(sum,zip(*rows)),flush=True)
    print('a b lambda depth  upper lower X Y pair_Y individual')
    for a,b,w,kmax in [(4,5,(13,6,1),3),(4,5,(12,8),4),(3,6,(8,8,2),4),
                         (3,5,(9,4,2),4),(4,5,(9,8,3),4),
                         (3,5,(8,6,1),4),(3,4,(6,4,2),4),(3,4,(7,4,1),4)]:
        for k in range(2,kmax+1):
            print(a,b,w,k,*check(a,b,w,k),flush=True)
