"""Finite exterior identities at powers of two, with exact rational counts."""
from fractions import Fraction as Q
from math import comb

assert __debug__


def check(m,l,W,B):
    # l initial columns have positive log radius W+1, others have its negative.
    # Maximal log fugacity W, exterior at the maximum. Log units are log 2.
    F=m+W+2
    c=1-l%2
    total=priced=gap=other=peak=defect=Q()
    hleft=hright=Q()
    for miss in range(l+1):
        for extra in range(m-l+1):
            d=miss+extra
            size=l-miss+extra
            count=comb(l,miss)*comb(m-l,extra)
            assert (-1)**(c+size)==(-1)**(d+1)
            s=W-d*(W+1)
            cap=F-size
            n=cost=Q()
            for v in range(cap+1):
                for u in range(cap+1-v):
                    t=u+B*v
                    f=s-t
                    mass=Q(2)**f
                    occ=mass/(1-(-1)**(c+size)*mass)
                    n+=occ
                    cost+=occ*Q(t,W)
                    if d==0:
                        gap+=Q(max(0,f),W)
                        defect+=Q(abs(f),W*(1+2**abs(f)))
            if d==0:
                assert n>0 and cost+gap-n==defect
                peak=n
            else:
                other+=count*cost
                # Elementary conditional mean bound on the two axes.
                assert W*cost<=2*n
            hleft+=count*n*(l-miss)
            hright+=count*n*extra
            total+=count*n
            priced+=count*cost
    # A second calculation of (4), by signed distances without splitting by size.
    identity=total-(l*total-hleft)-hright
    assert identity<=peak
    assert priced+gap-peak==defect+other
    # Full positive part equals its sum inside the peak cap.
    assert gap==sum(Q(W-u-B*v,W) for v in range(W//B+1)
                    for u in range(W-B*v))
    distance=Q()
    for d in range(2,m+1):
        for miss in range(max(0,d-m+l),min(d,l)+1):
            extra=d-miss
            cap=F-(l-miss+extra)
            multiplicity=comb(l,miss)*comb(m-l,extra)
            for depth in range(cap+1):
                for v in range(depth+1):
                    f=W-d*(W+1)-depth-(B-1)*v
                    distance+=Q((d-1)*multiplicity,2**(-f)-(-1)**(d+1))
    assert peak-identity==distance
    return defect/peak,other/peak,distance/peak


def main():
    count=0
    print("example ratios to peak count: smoothing, other price, distance loss")
    for m in (0,1,3,6,10):
        for l in sorted({0,m//2,m}):
            for B in (2,5):
                for W in (2,5,10,20):
                    rel=check(m,l,W,B)
                    count+=1
                    if m==6 and l==3 and B==2:
                        print("W",W,*(f"{float(x):.9f}" for x in rel))
    print("exact tests of budget, truncation and distance identities",count)


if __name__=="__main__":
    main()
