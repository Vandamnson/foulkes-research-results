"""Check the upper triangular slice and both transpositions of Section 3.

All examples have even dimension of W. A zero-j group is symmetric,
an odd-j group is exterior. No asymptotic size hypothesis is needed for
these linear algebra operations.
"""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement as sym
from itertools import permutations, product

PRIME = 1_000_003


def check_prime():
    p = PRIME
    assert all(p%d for d in range(2,1+int(p**0.5)))


@cache
def alternant(n):
    out = []
    for p in permutations(range(n)):
        s = (-1)**sum(p[i]>p[j] for j in range(n) for i in range(j))
        out.append((tuple(p[i]-i for i in range(n)),s))
    return out


def schur(weight, r, s, widths=None):
    # A nonzero highest label occurs among the weights of this honest module.
    out = {}
    shifts = [(p+q,x*y) for p,x in alternant(r) for q,y in alternant(s)]
    for u in weight:
        if widths and (u[0]>widths[0] or u[r]>widths[1]):
            continue
        if any(u[i]<u[i+1] for i in range(r+s-1) if i!=r-1):
            continue
        coeff = sum(sign * weight.get(tuple(x+y for x,y in zip(u,v)),0)
                    for v,sign in shifts)
        assert coeff>=0
        if coeff:
            out[u[:r],u[r:]] = coeff
    return out


def transpose(u, rank):
    return tuple(sum(x>=k for x in u) for k in range(1,rank+1))


def ordinary(f,w,J):
    n = len(J)

    @cache
    def rows(t):
        return [tuple(a.count(i) for i in range(n))
                for a in sym(range(n),t)]

    # Weight enumerator after the slice, transposed to symmetric powers.
    cur = {(0,)*(2*n):1}
    for j,e in sorted(Counter(J).items()):
        alphabet = []
        for m in range(f+1):
            i = j+m
            if (j,m)==(0,1) or i>w:
                continue
            alphabet.extend(u+v for u in rows(m) for v in rows(i))
        group = Counter(tuple(map(sum,zip(*part))) for part in sym(alphabet,e))
        old,cur = cur,Counter()
        for u,x in old.items():
            for v,y in group.items():
                cur[tuple(a+b for a,b in zip(u,v))] += x*y
    coeff = schur(cur,n,n,(f,w))
    return {(transpose(alpha,f),transpose(beta,w)):m
            for (alpha,beta),m in coeff.items()}


def derivative(mon,f):
    # Column in the stacked cross-block raising matrices.
    out = Counter()
    for l,group in enumerate(mon):
        for k,slot in enumerate(group):
            odd = (len(slot)-f)%2
            for b in slot:
                if b<f:
                    continue
                for a in range(f):
                    if a in slot:
                        continue
                    flips = sum(a<x<b for x in slot)
                    new = tuple(sorted((a,)+tuple(x for x in slot if x!=b)))
                    rest = group[:k]+group[k+1:]
                    if odd:
                        if new in rest:
                            continue
                        flips += k+sum(x<new for x in rest)
                    changed = tuple(sorted(rest+(new,)))
                    key = (a,b,mon[:l]+(changed,)+mon[l+1:])
                    out[key] += (-1)**flips
    return {k:v%PRIME for k,v in out.items() if v%PRIME}


def add_column(basis,col):
    while col:
        pivot = min(col)
        m = col[pivot]
        if pivot not in basis:
            inv = pow(m,-1,PRIME)
            basis[pivot] = {key:(v*inv)%PRIME for key,v in col.items()}
            return True
        for key,v in basis[pivot].items():
            u = (col.get(key,0)-m*v)%PRIME
            if u:
                col[key] = u
            else:
                col.pop(key,None)
    return False


def verify(f,w,J):
    n = len(J)
    assert 0 in J and w%2==0
    groups = []
    for j,e in sorted(Counter(J).items()):
        basis = combinations(range(f+w),f+j)
        groups.append((combinations if j%2 else sym)(basis,e))
    full,kept = Counter(), Counter()
    pivots = {}
    for mon in product(*groups):
        weight = tuple(sum(i in I for G in mon for I in G) for i in range(f+w))
        full[weight] += 1
        if any(sum(i>=f for i in slot)==1 for slot in mon[0]):
            # An invariant vanishing on the slice must be supported only
            # on these columns. Full column rank excludes that situation.
            assert add_column(pivots,derivative(mon,f))
        else:
            omitted = tuple(n-x for x in weight[:f])
            kept[omitted+weight[f:]] += 1

    assert sum(full.values())-sum(kept.values()) == len(pivots)
    actual = schur(kept,f,w)
    upper = ordinary(f,w,J)
    assert actual == upper, (actual,upper)
    labels = schur(full,f+w,0)
    strict = 0
    for (lam,_),m in labels.items():
        key = tuple(n-x for x in reversed(lam[:f])),lam[f:]
        m_up = upper.get(key,0)
        assert m<=m_up,(key,m,m_up)
        strict += m<m_up
    return (sum(full.values()),len(pivots),len(actual),len(labels),strict)


if __name__ == "__main__":
    check_prime()
    cases = [
        (2,2,(0,0,0)), (2,2,(0,0,1)), (2,2,(0,0,0,1)),
        (2,2,(0,1,1)), (2,2,(0,1,2)), (2,4,(0,0,1)),
        (2,4,(0,1,1)), (2,4,(0,0,2)), (2,4,(0,1,2)),
        (3,2,(0,0,0)), (3,2,(0,0,1)), (3,2,(0,1,1)),
        (3,4,(0,0)), (3,4,(0,1)), (3,4,(0,2)), (4,2,(0,0,1))
    ]
    print("rank modulus",PRIME)
    print("f w j-list -> full dimension, restricted rank, "
          "projected labels, full labels, strict bounds")
    data = []
    for case in cases:
        value = verify(*case)
        print(*case,"->",*value)
        data.append(value)
    totals = tuple(map(sum,zip(*data)))
    print("totals",*totals)
    assert totals[-1]>0
