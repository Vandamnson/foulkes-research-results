"""Compare the full anticommuting contraction to the simultaneous transfer."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def collapse(f,a):
    g = Counter()
    for row,c in f.items():
        if a%2 and len(set(row))<len(row):
            continue
        sign = (-1)**(a*sum(x>y for x,y in combinations(row,2)))
        g[tuple(sorted(row))] += c*sign
    return {k:w for k,w in g.items() if w}


def contractions(q,a,row):
    f = { (tuple(range(q)), *row): 1 }
    for l in range(q):
        out = Counter()
        for mon,c in f.items():
            prefix = 0
            for i,x in enumerate(mon):
                if len(x)>a and l in x:
                    u = tuple(k for k in x if k!=l)
                    out[mon[:i]+(u,)+mon[i+1:]] += c*(-1)**(prefix+x.index(l))
                prefix += len(x)
        f = {r:w for r,w in out.items() if w}
    return collapse(f,a)


def transfer(a,row):
    out = Counter()
    for idx in product(*row):
        if len(set(idx))<a:
            continue
        sign = (-1)**(sum(x>y for x,y in combinations(idx,2))
                      +sum(x.index(l) for x,l in zip(row,idx)))
        terms = tuple(tuple(k for k in x if k!=l) for x,l in zip(row,idx))
        out[(tuple(sorted(idx)),*terms)] += sign
    return collapse(out,a)


def main():
    for a,q in ((2,4),(2,5),(3,5),(3,6),(3,7),(4,6),(4,7)):
        choose = combinations if a%2==0 else combinations_with_replacement
        n = nonzero = 0
        symbols = combinations(range(q),a+1)
        for row in choose(symbols,a):
            left = contractions(q,a,row)
            right = transfer(a,row)
            eps = (-1)**(a*a*(a+1)//2)
            assert left=={key:eps*v for key,v in right.items()}
            n+=1
            nonzero+=int(bool(left))
        print('a',a,'q',q,'tested',n,'nonzero',nonzero)


if __name__=='__main__':
    main()
