"""Compare the two populations of contractions with a differential minor sum."""
from itertools import combinations,permutations
from collections import Counter
from math import factorial
from random import Random


def sign(w):
    return (-1)**sum(x>y for x,y in combinations(w,2))


def direct(word,m,q,faces):
    # The first site is the added volume. It remains distinguished up to
    # sorting the output, including when it becomes one of the exterior sites.
    out = Counter()
    def visit(sites,r,coef):
        if r==q:
            ext = [S for S in sites if len(S)==m-1]
            if tuple(sorted(ext))!=tuple(sorted(faces)): return
            low = tuple(sorted(S for S in sites if len(S)==m))
            out[low] += coef*sign([faces.index(S) for S in ext])
            return
        for j,S in enumerate(sites):
            if r not in S or len(S)<m: continue
            k = S.index(r)
            reduced = S[:k]+S[k+1:]
            if len(reduced)==m-1 and reduced not in faces: continue
            sg = (-1)**(k+sum(len(A)-m for A in sites[:j]))
            visit(sites[:j]+(reduced,)+sites[j+1:],r+1,coef*sg*(len(S)-m+1))
    visit((tuple(range(q)),)+word,0,1)
    return {a:c for a,c in out.items() if c}


def diff(word,letters):
    w = list(word)
    c = 1
    for S in letters:
        c *= w.count(S)
        if not c: return (),0
        w.remove(S)
    return tuple(w),c


def expected(word,m,q,faces):
    P = tuple(range(m))
    out = Counter()
    rem,c = diff(word,[P]*(m-1))
    out[rem] += m*c
    for J in combinations(range(q),m):
        for p in permutations(J):
            letters = []
            sg = sign(p)*(-1)**(m*(m-1)//2)
            for i,I in zip(p,faces):
                if i in I: break
                sg *= sign((i,)+I)
                letters.append(tuple(sorted((i,)+I)))
            else:
                rem,c = diff(word,letters)
                if c: out[tuple(sorted(rem+(J,)))] += sg*c
    return {a:c for a,c in out.items() if c}


def test(m,q):
    rng = Random(419*q+m)
    P = tuple(range(m))
    faces = [P[:i]+P[i+1:] for i in range(m)]
    subsets = list(combinations(range(q),m))
    inputs = [(P,)*m,(P,)*(m+1)]
    for _ in range(75):
        inputs.append(tuple(sorted([P]*rng.randrange(m)+rng.choices(subsets,k=m+1))))
    factor = None
    nz = 0
    for word in inputs:
        a = direct(word,m,q,faces)
        e = expected(word,m,q,faces)
        if e:
            nz += 1
            if factor is None:
                key = next(iter(e))
                factor = a[key]//e[key]
                assert abs(factor)==factorial(q-m+1)
        assert a=={k:factor*v for k,v in e.items()},(m,q,word,a,e)
    print("m q",m,q,"words",len(inputs),"nonzero",nz,"overall factor",factor)


if __name__=="__main__":
    for m in range(1,5):
        for q in (m+1,m+3): test(m,q)
