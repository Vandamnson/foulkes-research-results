"""Count solutions of the gradient test at c=a in three slot symmetries."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import isqrt
from reverse import powers, sub, weight, insert, factor, inverse

assert __debug__


def basis(B,a,symmetry):
    if symmetry=='alternating':
        return combinations(B,a)
    if symmetry=='symmetric':
        return combinations_with_replacement(B,a)
    return product(B,repeat=a)


def column(u,T,symmetry):
    units=powers(len(u),1)
    G=Counter()
    for e in units:
        j=e.index(1)
        if u[j]:
            G[e,sub(u,e),T]+=u[j]*factor(len(T))
    for i,t in enumerate(T):
        # P_i inverse is s_i times A_i inverse, so differentiate q, not r.
        for (q,r),c in inverse(u,t).items():
            for e in units:
                j=e.index(1)
                if not q[j]:
                    continue
                tnew=sub(q,e)
                sign=1
                if symmetry=='alternating':
                    sign,W=insert(tnew,T[:i]+T[i+1:])
                    sign*=(-1)**i
                else:
                    W=T[:i]+(tnew,)+T[i+1:]
                    if symmetry=='symmetric':
                        W=tuple(sorted(W))
                if sign:
                    G[e,r,W]-=sign*q[j]*c
    return G


def test(a,h,symmetry):
    # The symmetric basis here means coinvariant monomials, equivalent to averages.
    wt=tuple((a*a+h-1-i)//h for i in range(h))
    H=[(sub(wt,weight(T)),T) for T in basis(powers(h,a-1),a,symmetry)
       if min(sub(wt,weight(T)))>=0]
    F=sum(weight(T)==wt for T in basis(powers(h,a),a,symmetry))
    pivot={}
    p=10009
    assert all(p%k for k in range(2,isqrt(p)+1))
    for u,T in H:
        v={z:c%p for z,c in column(u,T,symmetry).items() if c%p}
        while v:
            k=min(v)
            if k not in pivot:
                pivot[k]={z:c*pow(v[k],-1,p)%p for z,c in v.items()}
                break
            w=v[k]
            for z,c in pivot[k].items():
                v[z]=(v.get(z,0)-c*w)%p
                if not v[z]:
                    del v[z]
    print(a,h,symmetry,'weight',wt,'target',len(H),'rank',len(pivot),'image',F)
    assert len(H)-len(pivot)==F


if __name__=='__main__':
    for a,h in [(2,3),(3,3),(3,4),(4,2)]:
        test(a,h,'labeled')
    for a,h in [(3,3),(4,3),(5,2),(6,2)]:
        for symmetry in ('symmetric','alternating'):
            test(a,h,symmetry)
