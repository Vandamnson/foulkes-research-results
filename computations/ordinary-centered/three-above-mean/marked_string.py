"""Supplementary check using the earlier Koszul coefficient routines."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-above-mean"))
from omega import add, exterior, G, product, signed, step, valid
from functools import cache

@cache
def delta(s,x,y,h):
    return add(product(G(s+x,y),G(s,x+h)),product(G(s+y,x),G(s,y+h)),-1)

def check(s,x,y,h,v):
    D=x+y
    d=h-v
    rhs=()
    for i in range(h):
        C=add(product(x+d,exterior(D+1,x+1+i)),
              product(y+d,exterior(D+1,x-i)),-1)
        if i<d:
            assert not any(add(C,add(signed(step(D,x,i+1),d-i-1),
                          signed(step(D,x,i),D+d-i)),-1))
        part=signed(C,G(s-1-i,D+h),G(i,h-1-i))
        if s>=50 and (s-h>=5 or v==2) and D%2==1:
            assert valid(part)
        rhs=add(rhs,part)
    assert not any(add(rhs,add(signed(delta(s,x,y,h-1),s+v),signed(delta(s,x,y,h),v),-1),-1))

if __name__=="__main__":
    small=large=0
    for s in range(5,12):
        for h in range(2,s):
            for v in range(1,h):
                for x in range(1,5):
                    for y in range(x+1,7):
                        check(s,x,y,h,v)
                        small+=1
    for s in [50,51]:
        for h in [2,3,7,s-5]:
            for v in sorted({1, min(h-1,2), h//2, h-1}):
                for x,y in [(1,2),(2,5),(4,5)]:
                    check(s,x,y,h,v)
                    large+=1
    for h in (46,47):
        check(50,46,47,h,2)
        large+=1
    print(small, "small identities")
    print(large, "identities with every summand checked")
