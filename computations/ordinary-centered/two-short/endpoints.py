"""Use the joint pencil and cubic rank test down to three core letters."""
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"consecutive-window"))
from ranks import endpoints


def extra(f,q):
    return comb(f+q-1,q)-comb(f+q-3,q-1)


def check(f,k):
    assert extra(f,1)==f-1 and extra(f,2)==(f*f-f+2)//2
    assert extra(f,3)==f*(f*f+5)//6
    assert all(extra(f,i)>=f for i in range(2,10))
    assert comb(k,k-2)>=k
    low=extra(f,1)*comb(k,3)+k*extra(f,3)
    assert low>2+f*f+k*k
    if k>=5:
        assert extra(f,3)*comb(k,2)>k+f*f+k*k
    for J in (0,comb(k,2)):
        B=comb(f-1,2)+f
        assert f*J*(k-2)+6*k*B>6*(2*J+f*f-f)
    if k<6:
        assert comb(f+2,3)>2*(k-1)
    else:
        assert f*(k-2)>=12


if __name__=="__main__":
    for f in (3,4):
        for k in range(4,1001):
            check(f,k)
        print("f",f,"joint ranks k=4 to 10",*[endpoints(f,k,k-1) for k in range(4,11)])
        print("f",f,"gains, copy counts and avoidance bounds through k=1000")
