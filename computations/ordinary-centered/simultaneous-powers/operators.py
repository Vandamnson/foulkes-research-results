"""Simultaneous-power operator on symmetric label orbits in tensor space.

A full-support word orbit is a set partition of the tensor positions. Exterior
slots occur by alternating positions, which commutes with our substitutions.
Rows compute the transposed operator in Section 5 of Powers.md. Use integers.
"""
from collections import Counter
from itertools import product

assert __debug__


def canonical(word):
    labels = {}
    return tuple(labels.setdefault(i,len(labels)) for i in word)


def orbits(h,r,prefix=(),used=0):
    if used+r < h:
        return
    if not r:
        yield prefix
        return
    for i in range(min(h,used+1)):
        yield from orbits(h,r-1,prefix+(i,),max(used,i+1))


def row(h,word):
    out=Counter({word:1})
    for i in range(h):
        pos=[j for j,x in enumerate(word) if x==i]
        sign=(-1)**len(pos)
        for images in product(range(h),repeat=len(pos)):
            if i not in images: continue
            new=list(word)
            for j,x in zip(pos,images):
                new[j]=x
            out[canonical(new)]+=sign
    return {k:x for k,x in out.items() if x}


def apply(M,f,a=0):
    out=Counter()
    for w,x in f.items():
        out[w]+=a*x
        for y,c in M[w].items():
            out[y]+=x*c
    return {k:x for k,x in out.items() if x}


def test(h,r):
    M={w:row(h,w) for w in orbits(h,r)}
    # AB has a three-step filtration with diagonal scalars 0,1-h,h+1.
    # A further zero factor suffices for BA including possible Jordan blocks.
    for w in M:
        f={w:1}
        for root in [h+1,1-h,0,0]:
            f=apply(M,f,-root)
        assert not f,(h,r,w,f)
    return len(M),sum(map(len,M.values()))


if __name__=='__main__':
    for r in range(1,8):
        stats=[test(h,r) for h in range(1,r+1)]
        print('positions',r,'blocks',r,'orbits',sum(x for x,y in stats),
              'nonzero entries',sum(y for x,y in stats))
