"""Relations and exact ranks inside simultaneous translation and highest kernels."""
from collections import Counter
from operators import (apply, change, compositions, derivative, joint, multiply,
                       operators, pair, power, rank, vectors)


def verify_commutation():
    tests = count = 0
    for k in range(6,32,2):
        F,G = pair(k)
        for P,l in [(F,2),(G,3)]:
            assert not derivative(P)
            assert all(len(mon)==l and sum(mon)==k for mon in P)
            assert max(max(m) for m in P)==k-l+1
            tests += 1
        if k > 10:
            continue
        # Intertwining on the entire supplied weight spaces, including
        # non-invariants. Derivatives act on slots and raisings act on both.
        for P in (F,G):
            for tail in ([2],[1,1]):
                wt = (k+5-sum(tail),*tail)
                for key in vectors(k+2,2,5,wt):
                    image = change(P,{key:1})
                    left = apply(operators,image)
                    right = Counter()
                    for (tag,j,x,slots),value in operators(key).items():
                        for (u,word),v in change(P,{(x,slots):value}).items():
                            right[tag,j,u,word] += v
                    assert left == {p:v for p,v in right.items() if v}
                    count += 1
    print("centered polynomials",tests,"commutator columns",count)


def check(n,k,q0,degree,wt):
    F,G = pair(k)
    R = q0
    donor = R+n*k
    cols,rels = [],[]
    for h in range(n+1):
        P = multiply(power(F,n-h),power(G,h))
        for v in joint(donor,q0-h,k-1,wt):
            image = change(P,v)
            assert image and not apply(operators,image)
            assert all(sum(u)==R and len(m)==q0+2*n for u,m in image)
            cols.append(image)
        if h==n or q0<h+3:
            continue
        for y in joint(donor+k,q0-h-3,k-1,wt):
            left,right = change(G,y),change(F,y)
            assert not apply(operators,left) and not apply(operators,right)
            P2 = multiply(power(F,n-h-1),power(G,h+1))
            assert change(P,left) == change(P2,right)
            rels.append({**{(h,t):v for t,v in left.items()},
                         **{(h+1,t):-v for t,v in right.items()}})
    assert rank(rels) == len(rels)
    assert len(cols)-rank(cols) == len(rels),(n,k,q0,degree,wt)
    return len(cols),len(rels)


if __name__ == "__main__":
    verify_commutation()
    for n,k,q0,dim,extra in ((1,6,3,2,8),(1,6,4,2,8),(1,6,5,3,3),
                              (2,6,4,2,7),(2,6,5,1,10),(1,8,4,2,8)):
        cases = cols = rels = overlap = 0
        donor = q0+n*k
        for degree in range(q0-1,q0+extra+1):
            for tail in compositions(degree,dim):
                wt = (donor+tail[0],)+tail[1:]
                if list(wt) != sorted(wt,reverse=True):
                    continue
                x,y = check(n,k,q0,degree,wt)
                cases += 1
                cols += x
                rels += y
                overlap += bool(y)
        print((n,k,q0,dim),"weights",cases,"columns",cols,"relations",rels,
              "weights with overlap",overlap)
