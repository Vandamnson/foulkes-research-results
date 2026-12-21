"""Compare both multiplicities with the older complementary exterior-power
calculation. It uses Newton recurrence on all colors with an extra alphabet,
without the grouped cycle extraction or the paired ratio.
"""
from pathlib import Path
import sys
from rows import coefficients
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-holes"))
from holes import character,raw,colored
assert __debug__


def check(a,tau,L,Y):
    b=a+Y
    h=a-2-L
    assert h>=len(tau)
    size=a*b-h-sum(tau)
    for n,f,q in ((a,b,L),(b,a,L+Y)):
        actual=coefficients(n,f,h,tau)
        alt=character(n,f-1,tau,(1,)*q)
        for m in range(tau[0]+1,size//2+1):
            assert actual[m]==alt[size-2*m],(a,tau,n,m)
    raw.cache_clear()
    colored.cache_clear()
    return 2*(size//2-tau[0])


if __name__=="__main__":
    total=0
    for tau in [(1,),(2,),(1,1),(3,),(2,1),(1,1,1)]:
        count=sum(check(a,tau,0,1) for a in
                  list(range(2+len(tau),14))+[21,37,64])
        print("Full height tau",tau,"both orientations",count,flush=True)
        total+=count
    for L,Y in [(1,1),(0,2),(2,1)]:
        count=check(13,(2,1),L,Y)
        print("L Y",L,Y,"both orientations",count)
        total+=count
    print("Individual multiplicities matched",total)
