"""Test the connecting map on a spanning set in small binary degrees."""
from itertools import combinations, permutations
from collections import Counter
from math import comb
from terms import G, mul, same
assert __debug__


def cycles(M,c,J):
    # Arguments are x,y1,...,yJ. Store exponents of the second coordinate only.
    # Before multiplying the J brackets, the y variables are alternating.
    for inds in combinations(range(c),J):
        for i in range(M-J+1):
            d = Counter()
            for a in permutations(inds):
                inv = sum(u>v for j,u in enumerate(a) for v in a[j+1:])
                d[(i,)+a] = (-1)**inv
            yield d


def bracket(d,j):
    output = Counter()
    for term,m in d.items():
        for p,sgn in ((j,1),(0,-1)):
            t = list(term)
            t[p] += 1
            output[tuple(t)] += sgn*m
    return {k:v for k,v in output.items() if v}


def restrict(d,j,M=None,c=None):
    output = Counter()
    for term,m in d.items():
        a,b = term[0],term[j]
        t = list(term)
        t.pop(j)
        if M is not None:
            # Mixed partials with opposite signs, followed by y=x.
            m *= (M-a)*b-a*(c-b)
            if not m:
                continue
            b -= 1
        t[0] += b
        output[tuple(t)] += m
    return {k:v for k,v in output.items() if v}


def rank(columns):
    # Exact elimination on sparse integer columns.
    pivots = {}
    for v in columns:
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                break
            z = pivots[i]
            v = {k:w for k in v.keys()|z.keys()
                 if (w:=z[i]*v.get(k,0)-v[i]*z.get(k,0))}
    return len(pivots)


def main():
    count = tested = 0
    for J in range(1,5):
        for c in range(J+1,7):
            for M in (2*J,2*J+3):
                rows = {}
                for cycle in cycles(M,c,J):
                    full = cycle
                    for j in range(1,J+1):
                        full = bracket(full,j)
                    assert not restrict(full,1)
                    out = Counter()
                    for j in range(1,J+1):
                        for k,v in restrict(full,j,M,c).items():
                            out[k] += (-1)**(j-1)*v
                    expected = restrict(cycle,1)
                    for j in range(1,J):
                        expected = bracket(expected,j)
                    assert same(out,{k:J*(M+c)*v for k,v in expected.items()})
                    if expected:
                        power = sum(next(iter(expected)))
                        rows.setdefault(power,[]).append(expected)
                    count += 1
                actual = {k:rank(columns) for k,columns in rows.items()}
                # Image of the restriction is the twice-divisible kernel
                # on the remaining J-1 arguments.
                start = 2*(J-1)+comb(J-1,2)
                poly = mul(G(1,M+c-2*J),G(c-J,J-1))
                assert actual=={start+i:v for i,v in enumerate(poly)}
                tested += 1
    print("alternating polynomial inputs",count)
    print("full exact image characters",tested)


if __name__=="__main__":
    main()
