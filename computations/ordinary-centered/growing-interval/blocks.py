"""Separate root and site bounds in the deletion estimate of Section 4.1."""
from fractions import Fraction as Q
from math import comb, factorial

assert __debug__


def delete(D,a,h,K,C,P):
    # Sum over the size of the block containing the deleted label.
    r=Q(2*D*K,a)
    s=Q(2*D*C,h)
    assert 0<r<1 and 0<s<1
    sites=roots=Q()
    for j in range(2,D+1):
        mult=comb(D-1,j-1)*factorial(j)*2**(j-1)
        u=mult*Q(K**j,a**(j-1))
        v=mult*P*Q(C,h)**j
        assert u<=j*K*r**(j-1)
        assert v<=j*P*Q(C,h)*s**(j-1)
        sites+=u
        roots+=v
    assert sites<=K*((1-r)**-2-1)
    assert roots<=P*Q(C,h)*((1-s)**-2-1)
    assert Q(P*C,h)+sites+roots<Q(1,2)
    return sum(a**(j-1)>h**j for j in range(2,D+1))


def masses(W,b,v,F):
    # One column bit and two scalar axes. The empty subset is exterior
    # for a nonnegative maximum at the empty bit, symmetric otherwise.
    peak=int(v>0)
    c=1-peak
    assert abs(v)>W+1 and b>W+1
    L=M=xi=Q()
    for bit in (0,1):
        u=Q(2)**(W+v*(bit-peak))
        sign=(-1)**(c+bit)
        for t in range(F-bit+1):
            for j in range(t+1):
                z=u*Q(2)**(-(t-j)-b*j)
                occ=z/(1-sign*z)
                assert occ>0
                if t<F-bit:
                    L+=z
                M+=j*occ
                if bit!=peak:
                    xi+=occ
    # Using the full cap on the left and the shorter singleton cap on
    # the right. Both moments must pay for one inverse root.
    assert 0<M*2**b<=8*L
    assert 0<xi*2**abs(v)<=8*L


def main():
    wrong=sums=controls=0
    for L in (20,24,32,48):
        for d in (2,4,6):
            for size in (8,16,32,64,128):
                a=2**L
                h=2**(L-d)
                if h<2**16:
                    continue
                bad=delete(size,a,h,3,2,16)
                wrong+=bad
                sums+=1
                controls+=bad>0
    print("deletion sums",sums,"including",controls,"with invalid absorption")
    print("individual failures of h^(-j) <= a^(1-j)",wrong)
    assert wrong>0
    calls=0
    for W in (0,1,5,11):
        for v in (-W-8,-W-2,W+2,W+8):
            for b in (W+2,W+4,W+10):
                for F in (3,6,12,17):
                    masses(W,b,v,F)
                    calls+=1
    print("pairs of normalized scalar and column bounds",calls)


if __name__=="__main__":
    main()
