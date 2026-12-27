"""Scalar local model for the three even corrections, with marked initial
factors. This isolates the operator identities. It is not a plethysm test."""
from collections import Counter
from fractions import Fraction
from math import factorial
assert __debug__
ground=(1,0,0)
inserted=(1,1,1)
replaced=(0,1,0)


def drive(op,key):
    a,s,t=key
    if op=='C': return s*t,(a,s-1,t-1)
    if op=='B': return a*t,(a-1,s,t-1)
    if op=='A': return s,(a+1,s-1,t)
    raise ValueError(op)


def diff(F,op):
    ans=Counter()
    for (raw,extra),b in F.items():
        for initial,sites in ((True,raw),(False,extra)):
            for j,key in enumerate(sites):
                m,new=drive(op,key)
                if not m: continue
                now=sites[:j]+(new,)+sites[j+1:]
                out=(now,extra) if initial else (raw,tuple(sorted(now)))
                ans[out]+=m*b
    return {k:v for k,v in ans.items() if v}


def correct(F,op,R):
    ans=Counter()
    i=0
    while F:
        if op=='B':
            factor=((1+i,0,i),)
            weight=Fraction((-1)**i,factorial(1+i)*factorial(i))
        else:
            assert i<=R
            factor=(inserted if op=='C' else replaced,)*i+(ground,)*(R-i)
            weight=Fraction((-1)**i,factorial(i))
        for (raw,extra),b in F.items():
            ans[raw,tuple(sorted(extra+factor))]+=weight*b
        F=diff(F,op)
        i+=1
    return {k:v for k,v in ans.items() if v}


def mixed(s,t): return (s+t) if min(s,t)>=2 else 0


def test(seq):
    F={(seq,()):1}
    R=sum(s for a,s,t in seq)
    total=sum(s+t for a,s,t in seq)
    for i,op in enumerate('CBA'):
        F=correct(F,op,R)
        for done in 'CBA'[:i+1]:
            assert not diff(F,done)
    top=0
    repeat=0
    for (raw,extra),w in F.items():
        assert all(a+s-t==1 for a,s,t in raw+extra)
        assert len(extra)==2*R+1
        assert sum(s for a,s,t in raw+extra)==R
        assert sum(s+t for a,s,t in raw+extra)==total
        assert not any(mixed(s,t) for a,s,t in extra)
        if raw==seq:
            top+=1
            assert extra==(ground,)*(2*R+1) and w==1
        else:
            assert sum(mixed(s,t) for a,s,t in raw)<total
        if any(s+t<=x+y-3 for (a,s,t),(b,x,y) in zip(raw,seq)):
            repeat+=1
        # One odd operation on a selected marked factor can remove
        # one U, one V, or neither. The top count remains strict.
        for j,(a,s,t) in enumerate(raw):
            for u,v in ((1,0),(0,1),(0,0)):
                if s<u or t<v: continue
                score=sum(mixed(x,y) for b,x,y in raw)-mixed(s,t)+mixed(s-u,t-v)
                assert (score==total-u-v)==(raw==seq)
                assert score<=total-u-v
    assert top==1 and repeat>0
    print("initial",seq,"terms",len(F),"large losses at one site",repeat)


if __name__=='__main__':
    for slots in [((1,3,3),),((2,3,4),),((0,4,3),),((2,4,5),),((1,3,3),(2,3,4))]:
        test(slots)
