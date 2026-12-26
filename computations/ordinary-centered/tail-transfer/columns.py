"""Multiply enlarged determinants with labeled sites and test their restrictions."""
from collections import Counter
from itertools import permutations, combinations


def product_of_minors(n,cols,start):
    poly={tuple(() for _ in range(n)):1}
    for col in cols:
        nextp=Counter()
        for seq in permutations(range(start,start+len(col))):
            sign=(-1)**sum(i>j for i,j in combinations(seq,2))
            for w,c in poly.items():
                z=list(w)
                for h,i in zip(col,seq): z[h]=tuple(sorted(z[h]+(i,)))
                nextp[tuple(z)]+=sign*c
        poly={w:c for w,c in nextp.items() if c}
    return poly


def raising(poly):
    # Test the highest equations Y < X < W1 < W2.
    for y in range(1,4):
        acted=Counter()
        for w,c in poly.items():
            for h,u in enumerate(w):
                if y not in u: continue
                v=list(u)
                v.remove(y)
                v.append(y-1)
                z=w[:h]+(tuple(sorted(v)),)+w[h+1:]
                acted[z]+=u.count(y)*c
        assert not any(acted.values())


def test(sizes,cols):
    n=len(sizes)
    old=product_of_minors(n,cols,1)
    for w in old:
        assert all(len(x)==s-2 for x,s in zip(w,sizes))
    extended=product_of_minors(n+len(cols),[(n+j,)+a for j,a in enumerate(cols)],0)
    raising(extended)
    kept={w[:n]:c for w,c in extended.items() if all(x==(0,) for x in w[n:])}
    assert kept==old and old
    for j,h in enumerate(sizes):
        if h<4: continue
        missed=[sum(x!=(0,) for x in w[n:]) for w in extended if w[j]==(0,)*(h-2)]
        assert min(missed)==h-2>h-4
    print("sizes",sizes,"columns",len(cols),"old terms",len(old),"enlarged terms",len(extended))


if __name__=="__main__":
    test((5,4,3),[(0,1,2),(0,1),(0,)])
    test((6,4,3),[(0,1),(0,1),(0,2),(0,)])
    test((7,5),[(0,1)]*3+[(0,)]*2)
    test((8,4,3),[(0,1,2),(0,1)]+[(0,)]*4)
    test((10,4),[(0,1)]*2+[(0,)]*6)
