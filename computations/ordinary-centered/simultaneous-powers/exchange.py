"""Evaluate the determinants in the covering equation and compare with J*."""
from collections import Counter
from functools import cache
from itertools import permutations,product
from math import prod
from random import Random

assert __debug__


def sign(word):
    return (-1)**sum(x>y for i,x in enumerate(word) for y in word[i+1:])


@cache
def minor(rows,cols,n):
    return sum(sign(p)*prod(n*(rows[i]==cols[j])-1
                             for i,j in enumerate(p))
               for p in permutations(range(len(rows))))


def test(m,h,raw,active,ext,slack):
    # Distinguished label 0, saturated labels 1,...,m. The outside sets
    # consist of a private first point followed by the prescribed raw labels.
    q=len(raw)
    r=sum(map(len,raw))
    e=h+len(set().union(*ext))
    n=q+e+m+1+slack
    inputs=tuple(d+(m+1+j,)+ext[j] for j,d in enumerate(active))
    assert len(set().union(*inputs))==q+e
    assert max(set().union(*inputs))<n
    images=tuple(permutations(range(1,m+1),h))
    def value(w):
        cols=[tuple(0 if i==w else i for i in D) for D in inputs]
        return sum(prod(minor((0,)+tuple(perm[i-1] for i in a)+b,c,n)
                        for a,b,c in zip(raw,ext,cols)) for perm in images)

    @cache
    def f(arg):
        if len(set().union(*arg))!=h or any(len(set(x))!=len(x) for x in arg):
            return 0
        total=0
        for perm in images:
            a=[tuple(perm[i-1] for i in x) for x in raw]
            if all(set(x)==set(y) for x,y in zip(a,arg)):
                total+=prod(sign(x)*sign(y) for x,y in zip(a,arg))
        return total

    initial=f(active)
    expected=initial
    for i in range(1,h+1):
        count=sum(i in slot for slot in active)
        for new in product(range(1,h+1),repeat=count):
            it=iter(new)
            changed=tuple(tuple(next(it) if x==i else x for x in slot)
                          for slot in active)
            expected+=(-1)**count*f(changed)
    mult=(-1)**(q+r)*n**(r+sum(map(len,ext)))
    main=value(0)
    assert main==initial*mult
    got=sum(value(w) for w in range(m+1))
    assert got==(m+1-h)*mult*expected,(m,h,got,expected)
    return initial,expected

def run():
    rng=Random(991119)
    for h in range(5):
        stats=Counter()
        for rep in range(90):
            m=h+1+rep%2 if h<=3 else h+rep%2
            q=rng.randrange(3,6)
            tags=range(1,h+1)
            while True:
                sizes=[rng.randint(0,min(2,h)) for j in range(q)]
                if sum(sizes)>=h:break
            def sample():
                while True:
                    x=tuple(tuple(rng.sample(tags,r)) for r in sizes)
                    if len(set().union(*x))==h:return x
            active=sample()
            raw=active if rep%2 else sample()
            ext=[]
            high=m+1+q
            for size in sizes:
                if not ext or rng.randrange(3):
                    ext.append((high,))
                    high+=1
                else:ext.append(ext[0])
            x,y=test(m,h,raw,active,ext,rng.randrange(3))
            stats['tested']+=1
            stats['nonzero input']+=int(x!=0)
            stats['nonzero sum']+=int(y!=0)
            stats['multiple occurrences in a slot']+=int(max(sizes)>1)
            stats['new coefficient']+=int(x==0 and y!=0)
        print(h,dict(stats))

if __name__=='__main__':
    run()
