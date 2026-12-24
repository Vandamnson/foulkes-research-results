"""The lattice and the weights in the phase estimates of Section 4.2."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod
from alternants import determinant

assert __debug__


def test(beta,v,W):
    # Logs in units of log 2, axis-two price 1. Take progressions of two.
    t=len(beta)+2
    m=len(v)
    best=tuple(int(w>0) for w in v)
    w=W-sum(max(j,0) for j in v) if W else -2-sum(max(j,0) for j in v)
    c=(sum(best)+1)%2 if W else m%2
    cap=m+W+8

    @cache
    def weight(I):
        return Q(2)**(w+sum(s*b for s,b in zip(v,I)))

    def flip(I,j):
        return I[:j]+(1-I[j],)+I[j+1:]

    def row(I,j,axes):
        assert j+sum(axes)+sum(I)<=cap
        assert sum(axes)>0 or (sum(I)+c)%2==1
        z=weight(I)*Q(2)**(-j-sum(b*h for b,h in zip(beta,axes)))
        assert z>0 and (z<1 or (sum(I)+c)%2==1)
        if (sum(I)+c)%2==1:
            assert z/(1+z)**2>=min(z,1/z)/4
        return [1,j,*axes,*I]

    # The weights for flipping one bit also enter the derivatives of L_+ and L_-.
    subsets=list(product((0,1),repeat=m))
    total=sum(map(weight,subsets))
    assert total==Q(2)**w*prod(1+Q(2)**u for u in v)
    assert max(map(weight,subsets))==weight(best)
    assert all(weight(I)<1 for I in subsets if (sum(I)+c)%2==0)
    for j in range(m):
        s=sum(min(weight(I),weight(flip(I,j))) for I in subsets if not I[j])
        assert s==total/(1+2**abs(v[j]))
    base=[int(i==0) for i in range(len(beta))]
    matrix=[row(best,1,base),row(best,2,base)]
    for i,b in enumerate(beta):
        ex=base[:]
        ex[i]+=1
        matrix.append(row(best,1,ex))
        row(best,2,ex)
    for j in range(m):
        J=flip(best,j)
        assert weight(J)==weight(best)*Q(2)**(-abs(v[j]))
        ex=[int(i==0) for i in range(len(beta))]
        matrix.append(row(J,1,ex))
        row(J,2,ex)
    assert len(matrix)==m+t
    assert abs(determinant(matrix))==1
    weight.cache_clear()
    return m,len(subsets)


def main():
    cases=weights=vertices=0
    for W in (0,1,4,15,50):
        start=cases
        for m in (0,1,2,5,9,12):
            for t in (3,4,6):
                beta=tuple(sorted(([1,W+5,3,2])[:t-2]))
                for sign in (1,-1):
                    v=tuple(sorted((sign*(-1)**i*(W+i%4+int(W>0))
                                    for i in range(m)),reverse=True))
                    nw,nv=test(beta,v,W)
                    cases+=1
                    weights+=nw
                    vertices+=nv
        print("W",W,"unimodular matrices",cases-start)
    print("lattice bases",cases)
    print("absolute column pair weight sums",weights)
    print("subset evaluations counting repeated vertices",vertices)


if __name__=="__main__":
    main()
