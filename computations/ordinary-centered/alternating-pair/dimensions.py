"""Conjugacy class estimates, gain and positive-source family."""
from math import comb
from itertools import combinations,combinations_with_replacement as words
from collections import Counter


def spectrum(y,z,m):
    k=len(y)
    twice=k*k-sum(n*n for n in Counter(y).values())+(2 if z else 0)
    if not twice: return
    loss=0
    for size in (2,4):
        spec=Counter((sum(a)+j*z)%m for a in combinations(y,size) for j in range(size))
        loss+=size*comb(k,size)-max(spec.values())
    assert loss>twice,(y,z,m,loss,twice)


if __name__=="__main__":
    for k in range(5,9):
        n=0
        for m in (2,3,4,5,6):
            for y in words(range(m),k):
                for z in range(m):
                    spectrum(y,z,m)
                    n+=1
        print(k,n,"finite-order spectra")
    old=0
    for k in range(5,65):
        sizes=range(2,k+1,2)
        src=sum(comb(k,i) for i in sizes)
        tgt=sum(i*comb(k,i) for i in sizes)
        assert src==2**(k-1)-1 and tgt==k*2**(k-2)
        gain=tgt-len(sizes)-4-k*k-(src if k>5 else 5)
        if k>=6:
            assert comb(k,2)+2*comb(k,4)>k*(k-1)+2
            assert 5*comb(k,5)>2*k
            assert gain>old
        old=gain
        if k<=10: print(k,"R0",src,"R",tgt,"gain",gain)
        if k==5: assert gain==4
        if k==6: assert gain==22
    for v in range(2,201):
        a,b=4*v-1,4*v
        n=2*v-1
        assert n+n+1==a and n*(b+4)+n*(b-2)+2==a*b
        assert 6*n==3*a-1-2
        assert 6*n+3*b==2*(a-1)-2+4*b
    print("gains through k=64, six-column area and twisted degrees v=2..200")
