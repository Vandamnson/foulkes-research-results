"""Polynomial check of the quadratic and paired substitutions in ordered slots."""
from collections import Counter
from functools import cache
from itertools import permutations, product, combinations_with_replacement
assert __debug__


def W(i,j):
    return (0,min(i,j),max(i,j))


def slot(k,i):
    # Equal k means the same bracket. Letters commute within that bracket.
    return (1,k,i)


def times(a,b):
    out = Counter()
    for m,x in a.items():
        for n,y in b.items():
            out[tuple(sorted(m+n))] += x*y
    return {m:x for m,x in out.items() if x}


@cache
def determinant(indices):
    out = Counter()
    for perm in permutations(indices):
        inversions = sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        out[tuple(sorted(W(i,j) for i,j in zip(indices,perm)))] += (-1)**inversions
    return {m:x for m,x in out.items() if x}


@cache
def minors(sizes,full):
    f = {():1}
    for j in sizes:
        f = times(f,determinant(tuple(range(0 if full else 1,j+1))))
    return f


def pairs(seq):
    if not seq:
        yield ()
        return
    if len(seq)%2:
        for i in range(len(seq)):
            for tail in pairs(seq[:i]+seq[i+1:]):
                yield ((seq[i],),)+tail
    else:
        for i in range(1,len(seq)):
            for tail in pairs(seq[1:i]+seq[i+1:]):
                yield ((seq[0],seq[i]),)+tail


def block(chunk):
    k,i = chunk[0]
    if len(chunk)==1:
        return {(W(0,0),slot(k,i)):1,(W(0,i),slot(k,0)):-1}
    l,j = chunk[1]
    # Accumulate before sorting so that repeated indices get multiplicity.
    out = Counter()
    for a,b,c,d,sign in ((0,0,i,j,1),(0,i,0,j,-1),(0,j,i,0,-1),(i,j,0,0,1)):
        out[tuple(sorted((W(a,b),slot(k,c),slot(l,d))))] += sign
    return out


@cache
def derivative(var,i):
    s,a,b = var
    if s:
        return (slot(a,0),) if b==i else ()
    return ((W(0,b),) if a==i else ())+((W(a,0),) if b==i else ())


def check(sizes,seq):
    poly = Counter()
    pairings = 0
    for choice in pairs(seq):
        pairings += 1
        f = {():1}
        for chunk in choice:
            f = times(f,block(chunk))
        poly.update(f)
    f = times(minors(sizes,True),poly)
    for i in (1,2,3):
        out = Counter()
        for mon,c in f.items():
            for j,a in enumerate(mon):
                for new in derivative(a,i):
                    out[tuple(sorted(mon[:j]+mon[j+1:]+(new,)))] += c
        assert not any(out.values()),(sizes,seq,i)
    level = sum(sizes)
    seen = {}
    for mon,c in f.items():
        if any(t==0 and a==0 and b>0 for t,a,b in mon):
            continue
        n = sum(t==0 and a>0 for t,a,b in mon)
        assert n>=level
        if n==level:
            seen[mon] = c
    extra = len(sizes)+(len(seq)+1)//2
    expected = times(minors(sizes,False),
                     {(W(0,0),)*extra+tuple(slot(k,i) for k,i in seq):pairings})
    assert seen==expected
    return len(f)


def run():
    total = cross = terms = 0
    for m in range(5):
        for ind in combinations_with_replacement((1,2,3),m):
            for cuts in product((0,1),repeat=max(0,m-1)):
                seq = tuple((sum(cuts[:t]),j) for t,j in enumerate(ind))
                for sizes in ((),(1,),(2,),(1,2)):
                    terms += check(sizes,seq)
                    total += 1
                    cross += any(cuts)
    for sizes,seq in [((3,),((0,2),(1,1),(2,3),(2,2),(2,3))),
                       ((2,2),((0,1),(1,2),(1,1),(1,2),(2,2),(3,1)))]:
        terms += check(sizes,seq)
        total += 1
        cross += 1
    print(total,"polynomial checks,",cross,"with multiple brackets,",terms,"terms")
    print("All three shear derivatives vanish and every leading part agrees.")


if __name__ == "__main__":
    run()
