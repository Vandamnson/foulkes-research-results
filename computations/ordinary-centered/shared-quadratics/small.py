"""Finite part of the site estimate. Two independent enumerations and splits."""
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"binary-brackets"))
from budget import lists
assert __debug__


def build(h,v,ell):
    # Unordered multisets by adjoining each pair with all possible repetitions.
    menu=[(1,2)]+[(t,s) for t in range(2,v+1) for s in range(min(t+1,h)+1)]
    def fill(pos,H,V,J,chosen):
        if V==0:
            if H==0 and J<=0:
                yield chosen
            return
        if V<J or H<J or H>2*V: return
        for i in range(pos,len(menu)):
            t,s=menu[i]
            if t>V: break
            if s<=H:
                yield from fill(i,H-s,V-t,J-(s>0),chosen+((t,s),))
    return fill(0,h,v,ell,())


def verify(g,e,h,v,ell,row):
    assert sum(t for t,s in row)==v and sum(s for t,s in row)==h
    assert sum(s>0 for t,s in row)>=ell
    D=sum(2+(t>1 and t%2) for t,s in row)
    nums=[2*(2+(t>1 and t%2))+t-s for t,s in row]+[1]*e
    assert sum(nums)==2*(D+1)
    amounts={0}
    for j in nums:
        amounts.update({j+r for r in amounts})
    low=max(r for r in amounts if r%2==0 and r<=D+1)
    # Independently record all differences by assigning a sign to each degree.
    gaps={0}
    for j in reversed(nums):
        gaps={m for d in gaps for m in (abs(d-j),d+j)}
    diff=min(d for d in gaps if (2*D+2-d)%4==0)
    assert 2*(D+1-low)==diff
    b=2*((9*g+21)//4)+1
    assert b%2 and 2*b>=9*g+20>2*(b-2)
    site_bound=D+2*((g+3+len(row)-ell)//2)+diff//2
    assert site_bound<=b
    return site_bound


if __name__=='__main__':
    total=0
    for g in range(1,7):
        caps=Counter()
        for e in (0,1):
            for ell in range(1,2*g+3-e):
                h=ell+g
                v=h+2-e
                rows=tuple(build(h,v,ell))
                assert rows==lists(h,v,ell)
                for row in rows:
                    caps[verify(g,e,h,v,ell,row)]+=1
            lists.cache_clear()
        print("g",g,"lists",caps.total(),"maximum",max(caps),"first odd width",2*((9*g+21)//4)+1)
        total+=caps.total()
    print(total,"lists")
