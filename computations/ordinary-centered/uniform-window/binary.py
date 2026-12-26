"""Binary-core highest polynomials and all eight anticommuting contractions."""
from collections import defaultdict
from itertools import permutations

# Pair (i,j,h) with h copies of Y in degree two. Singles are bits 2*i+c.
def add(out, E, mask, pairs, value):
    key = (E,mask,tuple(sorted(pairs)))
    out[key] += value
    if not out[key]:
        del out[key]


def contract(poly,d):
    out = defaultdict(int)
    row,c = divmod(d,2)
    for (E,mask,pairs),coeff in poly.items():
        if mask & (1<<d):
            sign = (-1)**((mask % (1<<d)).bit_count())
            add(out,E+1,mask^(1<<d),pairs,sign*coeff)
        for t,(i,j,h) in enumerate(pairs):
            delta = h if c else 2-h
            if not delta or row not in (i,j):
                continue
            new = 2*(i+j-row)+(h-c)
            if mask & (1<<new):
                continue
            # Derive past all singles, then insert the new single in order.
            sign = (-1)**(mask.bit_count()+(mask>>(new+1)).bit_count()+(row==j))
            add(out,E,mask|(1<<new),pairs[:t]+pairs[t+1:],sign*delta*coeff)
    return out


def raise_op(poly,j):
    out = defaultdict(int)
    for (E,mask,pairs),coeff in poly.items():
        assert E==mask==0
        for t,(x,y,h) in enumerate(pairs):
            if j==0 and h:
                new,mult = (x,y,h-1),h
            elif j>0 and j in (x,y) and j-1 not in (x,y):
                new,mult = (x-(x==j),y-(y==j),h),1
            else:
                continue
            add(out,E,mask,pairs[:t]+pairs[t+1:]+(new,),coeff*mult)
    return out


def check(name,poly,typ,core):
    for j in range(4):
        assert not raise_op(poly,j)
    for (_,_,pairs) in poly:
        assert tuple(sum(i in (x,y) for x,y,h in pairs) for i in range(4))==typ
        assert sum(h for x,y,h in pairs)==core[1] and sum(core)==2*len(pairs)
    state = {(0,255,pairs):a for (_,_,pairs),a in poly.items()}
    for d in range(8):
        state = contract(state,d)
    assert {pairs:a for (e,m,pairs),a in state.items() if m==0 and e==8} == {
        pairs:a for (_,_,pairs),a in poly.items()}
    for d in range(8):
        assert not contract(state,d)
    print(name, "terms",len(poly),"solution terms",len(state),
          "rows",typ,"core",core,"all contractions vanish")


if __name__ == "__main__":
    D,L = defaultdict(int),defaultdict(int)
    for p in permutations(range(3)):
        sign = (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
        add(D,0,0,tuple((0,i+1,h) for i,h in enumerate(p)),sign)
    for j in range(1,4):
        x,y = [i for i in (1,2,3) if i!=j]
        add(L,0,0,((0,j,0),(x,y,0)),(-1)**(j+1))
    check("determinant",D,(3,1,1,1),(3,3))
    check("Pfaffian",L,(1,1,1,1),(4,0))
    prod = defaultdict(int)
    for (_,_,pairs),a in D.items():
        for (_,_,others),b in L.items():
            add(prod,0,0,pairs+others,a*b)
    check("product",prod,(4,2,2,2),(7,3))
