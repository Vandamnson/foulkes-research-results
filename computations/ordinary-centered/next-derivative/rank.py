"""Boundary D=2n-4. Weighted ranks, paired derivative counts."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'cap-separation'))
import steps
from two_donors import check

def corners(p):
    m=p-1
    d=2*p-1
    assert p>=7 and m>=6
    assert 4*(p-1)-2*(d-p)>=p
    assert p+2*(m-2)>d
    for i in range(2,m+1):
        if i*(p+1-i)<=d:
            assert i in (2,m) and i*(p+1-i)==d-1
    touches=(p-1,p-1,1,1,p-2,p-2,4)
    assert len(touches)<=p and sum(touches)==4*p
    assert sum(x==p-1 for x in touches)==2 and max(touches)<p

if __name__=='__main__':
    for p in range(7,1001):corners(p)
    print('paired derivative and endpoint counts p=7..1000',flush=True)
    print('map n excess Y columns source kernel rank')
    for n in (8,9,10):
        for y in (n,n+(n-4)//2):
            check(n,n-4,y,False)
        for y in (2,3,4):
            check(n,n-4,y,True)
    check(8,4,8,True)
