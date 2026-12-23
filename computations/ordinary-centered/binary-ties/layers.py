"""Exhaust the possible types of maps on filtered pieces, ignoring ranks."""
from math import comb
from itertools import product
from collections import Counter
assert __debug__

# (order, number restricted, sum of previous orders)
initial = {(1,0,0), (2,0,0), (2,1,1), (3,0,0), (3,1,1),
           (3,1,2), (3,2,3), (4,1,1), (4,2,5)}


def tri(j):
    return j*(j+1)//2


def refine(layer,k,full):
    K,t,w = layer
    if K>=k or (t and not full):
        return {layer}
    return (refine((K+1,t,w),k,full) |
            refine((K+1,t+1,w+K),k,full))


def parameters(rows,q,v):
    for K,t,w in rows:
        assert K<=q and t<=v+1 and 2*w<=4+t*q
        assert tri(t)<=w<=K*t-tri(t)


def feasible(l,E,src,tgt):
    K,t,w = src
    J,r,y = tgt
    delta = l+r-t
    e = tri(l)+E+y-w
    assert delta>=0
    if delta==0:
        return e==0
    return e>=K*delta+comb(delta,2)


def main():
    # All v>=5 evolve in the same way. For a zero extremal layer
    # there is simply no arrow on that layer.
    count = Counter()
    rows = {v:initial for v in range(1,10)}
    for v,items in rows.items():
        parameters(items,4,v)
    for l,q in ((2,4),(3,6),(4,9)):
        K = l+1
        curr = {v:set().union(*(refine(o,K,v>=l) for o in old))
                for v,old in rows.items()}
        out = {v:s.copy() for v,s in curr.items()}
        A = (K,l-1,tri(l-1))
        B = (K,l,tri(l))
        C = (K,0,0)
        D = (K,1,l)
        # Prior outgoing kernel can modify the target without affecting
        # either of its two receiving layers C,D.
        more = {(K+1,1,K), (K+1,2,2*K-1), (K+2,2,2*K+1)}
        kernels = {(K+1,l-1,tri(l-1)),(K+1,l,tri(l)),(K+2,l,tri(l))}
        if l==4:
            more,kernels = set(),set()
        for v,s in curr.items():
            parameters(s,q,v)
            assert all(t==0 or t<=l for _,t,_ in s)
            assert all(t or order==K for order,t,w in s)
            if v<l:
                continue
            assert all(t!=l or layer==B or w>tri(l)+1
                       for layer in s for _,t,w in [layer])
            target = curr[v-l+1] | (kernels if v-l+1>=l else set())
            for src,tgt,E in product(s,target,range(-tri(l),2 if l<4 else 1)):
                count[l,"tested"] += 1
                if feasible(l,E,src,tgt):
                    assert (src,tgt,E) in {(B,C,0),(A,C,1),(B,D,1)},(l,src,tgt,E)
                    count[l,"available"] += 1
            if l<4:
                # Check new coker of f does not receive from an A or any
                # remaining layer at the smallest h except B. Higher h
                # layers have been processed before A.
                for src in s-{B}:
                    assert not feasible(l,1,src,(K+1,1,K)),(l,src)
                for tgt in target-{C}:
                    assert not feasible(l,1,(K+1,l,tri(l)),tgt),(l,tgt)
                assert not feasible(l,1,B,C)
                assert not feasible(l,1,(K+1,l,tri(l)),C)
                assert feasible(l,1,B,(K+1,1,K))
                assert feasible(l,1,(K+1,l,tri(l)),(K+1,1,K))
                out[v].update(kernels)
                out[v-l+1].update(more)
        for v,s in out.items():
            parameters(s,q+int(l<4),v)
        print("page",l,"pairs and offsets",count[l,"tested"],
              "passing the weight test",count[l,"available"],
              "possible labels after",len(set.union(*out.values())))
        rows = out
    for v,s in rows.items():
        for K,t,w in s:
            assert w<=tri(5+t)-tri(5)
    print("largest shift by restricted count on the final page",
          [max(w for K,t,w in set.union(*rows.values()) if t==r) for r in range(5)])
    # Directly check the spacing implication for all patterns of up to 8 drops.
    good = total = 0
    for n in range(1,9):
        for g in product(range(4),repeat=n):
            total += 1
            ok = (all(sum(g[i:i+2])<=4 for i in range(n-1)) and
                  all(sum(g[i:i+3])<=6 for i in range(n-2)))
            if max(g)<=2:
                assert ok
            if not ok:
                continue
            good += 1
            for i in range(n):
                for j in range(i+1,n):
                    l = j-i+1
                    E = sum(g[i:j+1])-1-comb(l,2)-1
                    assert E<=(1 if l<=3 else 0 if l==4 else -1)
    print("patterns",total,"inside the shape criterion",good)


if __name__=="__main__":
    main()
