"""Restore a row after the sign twist and test the exact LR identity."""
from collections import Counter
from fractions import Fraction
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"even-columns"))
from sectors import chi,classes,parts,convolve
from filling import mult,transpose
assert __debug__


@cache
def lr(a,b,nu):
    if sum(nu)!=sum(a)+sum(b):
        return 0
    val=sum(Fraction(chi(a,x)*chi(b,y)*chi(nu,x+y),u*v)
            for x,u in classes(sum(a)) for y,v in classes(sum(b)))
    assert val.denominator==1 and val>=0
    return int(val)


@cache
def alternating(groups):
    pol={():Fraction(1)}
    for i,m in groups:
        block=Counter()
        for outer,z in classes(m):
            term={():Fraction((-1)**(m-len(outer)),z)}
            for k in outer:
                term=convolve(term,{tuple(k*q for q in p):Fraction(1,y) for p,y in classes(i)})
            block.update(term)
        pol=convolve(pol,block)
    return pol


def exterior(shape,groups):
    v=sum(x*chi(shape,p) for p,x in alternating(groups).items())
    assert v>=0 and v.denominator==1
    return int(v)


def inside(a,b):
    return len(a)<=len(b) and all(x<=y for x,y in zip(a,b))


def main():
    seen=Counter()
    best=None
    for n in range(2,10):
        for b in parts(n):
            g=2*b[0]-n
            if g<=0 or len(b)<2:
                continue
            core=(b[0]-g,)+b[1:]
            assert core[0]>=core[1] and 2*max(core)==sum(core)
            for q in range(1,min(8,16-n)):
                for B in parts(q,b[-1]):
                    for r in range(1,q+1):
                        for A in parts(r,g):
                            if not inside(A,B):
                                continue
                            for D in parts(q-r,b[-1]):
                                if not inside(D,B):
                                    continue
                                val=lr(A,D,B)
                                got=lr((g,)+A,core+D,b+B)
                                assert got==val
                                seen["LR equalities"]+=1
                                seen["positive"]+=val>0
                                seen["multiplicity above one"]+=val>1
                                seen["at least three long columns"]+=len(b)>=3
                                case=(val,b,A,D,B)
                                best=max(case,best) if best else case
    for m in range(1,6):
        for groups in (((2,m),),((3,m),),((2,m),(3,1)),((2,1),(2,m))):
            n=sum(i*t for i,t in groups)
            g=sum(t for i,t in groups)
            old=tuple((i-1,t) for i,t in groups)
            for A in parts(n-g,g):
                original=mult(transpose((g,)+A),groups)
                smaller=exterior(transpose(A),old)
                seen["unsigned controls changed"]+=mult(transpose(A),old)!=smaller
                assert original==smaller
                seen["maximal column multiplicities"]+=1
                seen["positive maximal column multiplicities"]+=original>0
    for label,total in sorted(seen.items()):
        print(label,total)
    print("example multiplicity, b, A, D, B",best)
    assert seen["positive maximal column multiplicities"] and seen["positive"]


if __name__=="__main__":
    main()
