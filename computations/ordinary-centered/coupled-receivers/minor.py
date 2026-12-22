"""Check the extra determinant by literal expansion in square-zero variables."""
from collections import defaultdict
from itertools import permutations, product
from plan import rows, actual

assert __debug__


def sign(p):
    return (-1)**sum(x > y for j,x in enumerate(p) for y in p[j+1:])


def power_four():
    # Columns first, a 16-tuple of exponents. No truncation in this step.
    det = {tuple(int(v == i) for v in p for i in range(4)):sign(p)
           for p in permutations(range(4))}
    table = {(0,)*16:1}
    for _ in range(4):
        new = defaultdict(int)
        for u,c in table.items():
            for m,s in det.items():
                new[tuple(x+y for x,y in zip(u,m))] += c*s
        table = {m:v for m,v in new.items() if v}
    return table


def diff_block(table, start, rs):
    D = tuple(int(x in r) for x in range(start,start+4) for r,_,_,_ in rs)
    surviving = {}
    for key,value in table.items():
        residual = tuple(a-b for a,b in zip(key,D))
        if min(residual) < 0 or max(residual) > 1:
            continue
        for a,b in zip(key,D):
            if b:
                value *= a
        S = frozenset((i%4,start+i//4) for i,x in enumerate(residual) if x)
        surviving[S] = value
    return surviving


def corrections(k, M, blocks):
    rs = rows(k,M)
    cells = set(product(range(k),range(3*M)))
    filled = {(v,x) for v,(r,_,_,_) in enumerate(rs) for x in r}
    if k == 4:
        single = set()
        scale = 1
        for proj in blocks:
            assert len(proj) == 1
            [(support,value)] = proj.items()
            single.update(support)
            scale *= value
        assert single == cells-filled and scale == 576**3
    else:
        # Use the already proved chain coefficient rule beyond order four.
        single = cells-filled
        scale = 1
    totals = hits = 0
    for bits in product((0,1),repeat=k//2):
        rr = actual(rs,bits)
        cols = [next(iter(set(r)-set(rr[v])))
                for v,(r,_,_,p) in enumerate(rs) if p is not None]
        row_ids = [v for v,(_,_,_,p) in enumerate(rs) if p is not None]
        wanted = cells-{(v,x) for v,r in enumerate(rr) for x in r}
        terms = defaultdict(int)
        for pi in permutations(range(len(cols))):
            extra = {(v,cols[pi[i]]) for i,v in enumerate(row_ids)}
            totals += 1
            if single & extra:
                continue
            hits += 1
            terms[frozenset(single | extra)] += sign(pi)*scale
        assert terms == {frozenset(wanted):scale}
    print("gap",k,"determinant terms",totals,"survive",hits,
          "unnormalized coefficient",scale)


if __name__ == "__main__":
    tab = power_four()
    assert len(tab)==10147 and tab[(1,)*16]==576
    rs = rows(4,4)
    blocks = [diff_block(tab,4*i,rs) for i in range(3)]
    print("gap 4 augmented rows", [r for r,_,_,_ in rs])
    print("gap 4 surviving differentiated terms", [len(q) for q in blocks])
    corrections(4,4,blocks)
    for k in range(5,15):
        corrections(k,k+k%2,())
