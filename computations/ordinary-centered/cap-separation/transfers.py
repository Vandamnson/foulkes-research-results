"""Check the exceptional degrees by transfers and binary finite-field evaluations."""
from steps import cache
from two_donors import check
from math import isqrt
from quotient import P

def budgets():
    for p in range(7,1001):
        m=p-1
        for i in range(2,p):
            assert i*(p+1-i)>=2*p-2
            if i*(p+1-i)==2*p-2:assert i in (2,p-1)
        val=(p-1,p-1,p-2,p-2,2,0)
        assert m>=len(val) and sum(val)==2*(2*p-2) and max(val)<p
        assert 2*p-2<p+2*(m-2)
        for k in (2,3):
            for d in range(k,7,k):
                # Keep one block of size >= 2 in reserve, whenever present.
                assert 5+2+d-k>=d+k
    print('transfer and degree bounds p=7..1000',flush=True)

if __name__=='__main__':
    assert all(P%i for i in range(2,isqrt(P)+1))
    budgets()
    print('map n excess Y columns source kernel rank')
    for n in (8,9,10,11,12):
        t=n-5
        for y in sorted({n,n+t//2}):
            check(n,t,y,False)
        if n<=9:
            for y in (2,3,4):check(n,t,y,True)
    check(8,3,8,True)
