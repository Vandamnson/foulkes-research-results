"""Independent cost, transitions and small matrix regimes, over the integers."""
from fractions import Fraction as Q
from math import comb
assert __debug__


def F(p,g):
    n,r=divmod(p,g)
    return (p*p+n*g*g+r*r)//2


def D(p,g):
    return F(p,g)+p


def threshold(d,q):
    K,r=divmod(d,q)
    val=K*(d+1)-q*comb(K+1,2)
    assert 2*q*(val-K)==d*(d-q)+r*(q-r)
    return K,val


def matrix(a,g,p):
    return (a+1)**g < 2*(a-p+1)**g or 16*g*p*p<=a*a


def transitions(p,g):
    # v is the transverse size on the designated inside lists.
    # At fixed v and j the combined gain from exterior donors is at most v.
    total=0
    tight=0
    for l in range(p+1):
        for v in range(F(l,g)+1):
            u=D(p,g)-D(l,g)+v
            assert 0<=u<=D(p,g)
            for j in range(min(p-l,g)+1):
                h=l+j
                for n1 in range(j*h+1):
                    for n2 in range(v+1):
                        for n3 in range(v-n2+1):
                            w=v+n1-n2-n3
                            assert 0<=w<=F(h,g)
                            r=D(p,g)-D(h,g)+w
                            assert u-r>=j+n2+n3
                            assert u-j-n3>=r and u-j-n2>=r
                            if j+n2+n3:
                                assert h>l or (h==l and w<v)
                            else:
                                assert (l,v)==(h,w)
                            total+=1
                            tight+=(u-r==j+n2+n3)
    return total,tight


if __name__=="__main__":
    count=0
    for g in range(1,65):
        vals=[0]
        for p in range(1,201):
            vals.append(max(vals[p-j]+j*(p+1) for j in range(1,min(p,g)+1)))
            assert D(p,g)==vals[-1] and F(p,g)<=p*p
            count+=1
    print("cost recurrence",count)
    for p,g in ((1,1),(2,2),(3,1),(4,3),(6,1),(6,6),(7,2)):
        print("p g transitions tight",p,g,*transitions(p,g))
    n=0
    for a in range(2,61):
        for g in range(1,a):
            for L in range(1,a):
                q=g+D(L,g)
                if q>a+g-1 or not matrix(a,g,L):
                    continue
                assert F(L,g)<=a and all(matrix(a,g,p) for p in range(L+1))
                for t in range(1,min(a,a+g-q+1)):
                    d=a+g-t
                    K,H=threshold(d,q)
                    assert 1<=K<=a and d>=q
                    assert H==max(j*(d+1)-q*comb(j+1,2) for j in range(1,K+1))
                    n+=1
    print("admissible degree tuples",n)
