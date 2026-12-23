"""Integer tests for the comparison incorporating the two differences."""
from math import isqrt
assert __debug__


def parameters(a,nu):
    q,L = nu[0],len(nu)+2
    P = sum(nu)+2*q
    assert 3<=q<L<=a and nu[-1]>=1 and tuple(sorted(nu,reverse=True))==nu
    tau = (q,q)+nu
    vals = []
    for w in range(q-1):
        R = sum(max(0,j-w) for j in tau)
        Y = min(L-w-1,P//(w+2)-1)
        val = q+(Y+2)*(Y+1)//2+(L-w-Y)*(a-w)-R
        vals.append(val)
    return L,q,P,vals


def test(a,nu,B,verbose=False):
    L,q,P,vals = parameters(a,nu)
    V = isqrt(2*B-1)+1
    if not (B>=q and 2*(B+P)<=L*L and V<=L-3):
        return False
    H = max(V+(P+L-1)//L,max(nu[j-1]+j for j in range(1,V+1)))
    if verbose:
        print("V,H,positive bound,rank bound",V,H,min(vals),max(L-H+3,L-q+1)*(a-H+1))
    return H<=L and B<min(vals) and B<max(L-H+3,L-q+1)*(a-H+1)


def simple(a,nu,B):
    q,L = nu[0],len(nu)+2
    assert 3<=q<L<=a and B>=q and min(nu)>0 and tuple(sorted(nu,reverse=True))==nu
    P = sum(nu)+2*q
    V = isqrt(2*B-1)+1
    D = isqrt(P-1)+1
    Q = max(q,V)
    return L>=V+3*D and L>q+D and (L-q-D)*(a-Q-D)>B+P


def main():
    # Use exact squares to check rounded thresholds independently.
    from collections import Counter
    C = Counter()
    for L in (60,91,125,201,342,509):
        for q in sorted({3,L//10,L//3,L//2,2*L//3,L-3*isqrt(L),L-2}):
            for shape in ((q,)+(1,)*(L-3),(q,)*3+(2,)*(L-5),
                          (q,)+tuple(max(1,q//(i*i)) for i in range(2,L-1))):
                P = sum(shape)+2*q
                D = isqrt(P)+int(isqrt(P)**2!=P)
                gap = L-q-D
                if gap<=0 or L<=3*D:
                    continue
                for B in sorted({q,L+1,L*L//16,L*L//8,(L-3*D)**2//2,
                                 (L-3*D)**2//2+1,q*q//2,q*q//2+1}):
                    if B<q:
                        continue
                    V = isqrt(2*B)+int(isqrt(2*B)**2!=2*B)
                    Q = max(q,V)
                    least = max(L, Q+D+(B+P)//gap+1)
                    if least>L:
                        assert not simple(least-1,shape,B)
                        C["rejected below threshold"] += 1
                    for a in (least,least+L):
                        assert simple(a,shape,B)==(2*B<=(L-3*D)**2)
                        if simple(a,shape,B):
                            assert test(a,shape,B)
                            C["simple implies detailed"] += 1
                            C["q >= V" if q>=V else "q < V"] += 1
                            C["beyond the profile endpoint"] += int(2*B>(L-q)**2)
                            C["at rounded height threshold"] += int(V+3*D==L)
    for key in sorted(C):
        print(key,C[key])
    assert min(C.values())>0


if __name__=="__main__":
    main()
