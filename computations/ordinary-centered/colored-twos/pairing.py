"""Test the two separate averages and their adjoint pairing for q=2."""
from collections import Counter
from itertools import permutations, product
from fractions import Fraction as Q
from math import prod, factorial


def parity(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])


def initial():
    # Four cofactors on three letters, selecting the third once per site.
    out = Counter()
    for hits in permutations(range(4)):
        if any(i==j for i,j in enumerate(hits)):
            continue
        choices = []
        for i,j in enumerate(hits):
            a,b = [k for k in range(4) if k not in (i,j)]
            sign = parity([a,b,j,i])
            choices.append([(b,sign),(a,-sign)])
        for seq in product(*choices):
            out[tuple(sum(l==i for l,c in seq) for i in range(4))] += prod(c for l,c in seq)
    return {x:c for x,c in out.items() if c}


def pair(a,b,c,d):
    # [ab]^2[cd]^2, encoded by degrees in the second row.
    ans = {}
    for x,y in product(range(3),repeat=2):
        exp = [0]*4
        exp[a],exp[b],exp[c],exp[d] = x,2-x,y,2-y
        ans[tuple(exp)] = [1,-2,1][x]*[1,-2,1][y]
    return ans


def summed(tables):
    ans = Counter()
    for f in tables:
        ans.update(f)
    return {x:c for x,c in ans.items() if c}


def sym(count):
    return factorial(len(count))//prod(factorial(m) for m in Counter(count).values())


def group(x,y,z):
    return tuple(sorted(x)),tuple(y),tuple(sorted(z))


def mult(P,T):
    R = Counter()
    for (a,b,c),x in P.items():
        for (d,e,f),y in T.items():
            R[group(a+d,b+e,c+f)] += x*y
    return {k:c for k,c in R.items() if c}


def table(P,noccupied,nmarked):
    # Store coefficient sums per permutation orbit. No pooling of the
    # two ordinary groups. Keep the distinguished two-sites ordered.
    R = Counter()
    for ex,c in P.items():
        cut = noccupied+nmarked
        R[group(ex[:noccupied],ex[noccupied:cut],ex[cut:])] += c
    return R


def inner(F,G):
    # First argument averaged. The second may still be unaveraged.
    return sum(Q(c*G.get((a,b,e),0)*2**sum(i!=1 for i in a+b+e),
                 sym(a)*sym(e)) for (a,b,e),c in F.items())


def pool(F):
    # Pooling ordinary occupied and empty sites would average over a
    # different group. Redistribute the orbit totals hypergeometrically.
    S = Counter()
    for (a,b,e),c in F.items():
        S[tuple(sorted(a+e)),b] += c
    R = Counter()
    for (all_,b),c in S.items():
        nt = Counter(all_)
        for i,j in product(range(6),repeat=2):
            if i+j>5:
                continue
            first = (0,)*i+(1,)*j+(2,)*(5-i-j)
            rest = nt-Counter(first)
            if sum(rest.values())!=len(all_)-5:
                continue
            last = tuple(sorted(rest.elements()))
            R[first,b,last] += Q(c*sym(first)*sym(last),sym(all_))
    return R


if __name__=='__main__':
    P = [pair(0,i,*[j for j in range(1,4) if j!=i]) for i in (1,2,3)]
    S = summed(P)
    assert initial()=={k:2*v for k,v in S.items()}
    # b=20. Occupied ordinary degrees (3,3,3,3,3). The fifth site
    # shares a block with three empties. Distinguished block of size 4
    # has two two-sites, and eight empties remain in the last two blocks.
    D = mult(table(initial(),4,0),table(S,1,0))
    for j in range(2):
        D = mult(D,table(S,0,0))
    tests = [mult(D,table(J,0,2)) for J in [P[0],summed(P[1:])]]
    gram = [[inner(x,y) for y in tests] for x in tests]
    det = gram[0][0]*gram[1][1]-gram[0][1]*gram[1][0]
    assert det>0
    wrong = mult(pool(D),table(P[0],0,2))
    assert inner(wrong,wrong)!=inner(tests[0],tests[0])
    print('cofactor coefficient terms',len(initial()))
    print('support sizes',list(map(len,tests)))
    print('Gram determinant',det)
    print('separate vs pooled norm ratio',inner(tests[0],tests[0])/inner(wrong,wrong))
