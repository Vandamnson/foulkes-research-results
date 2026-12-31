"""Insert in both groups on finite weight spaces with few omitted letters."""
from collections import Counter
from itertools import combinations
from centering import rank_columns, P


def monomials(q, size, f, odd, length, budget):
    core = set(range(f))
    symbols = sorted((len(core.difference(z)), z)
                     for z in combinations(range(q),size))

    def visit(row, start, left):
        if len(row)==length:
            yield row, left
            return
        for i in range(start,len(symbols)):
            cost, term = symbols[i]
            if cost > left:
                break
            yield from visit((*row,term), i+int(odd), left-cost)

    yield from visit((),0,budget)


def derivative(q, odd, col):
    out = Counter()
    for (inserted,us,xs),c in col.items():
        for z in range(inserted[-1]+1 if inserted else 0, q):
            for i,u in enumerate(us):
                if z in u:
                    continue
                w = tuple(sorted((z,*u)))
                if not odd and w in xs:
                    continue
                flips = sum(k<z for k in u)
                # The markers sort by omission cost and lexicographic order.
                # Receptors are always stored in lexicographic order.
                flips += i if odd else sum(y<w for y in xs)
                row = (*inserted,z),us[:i]+us[i+1:],tuple(sorted((*xs,w)))
                out[row] += c*(-1)**flips
    return {key:c for key,c in out.items() if c}


def test(a,s,t,d,j,p,odd):
    f, q = s-t, a+s
    m = max(0,d+1-f)
    assert j>m and j+p<=a-1

    def columns():
        for markers, remainder in monomials(q,d,f,odd,j,a//2):
            for old, _ in monomials(q,d+1,f,not odd,p,remainder):
                col = {((),markers,tuple(sorted(old))):1}
                for _ in range(j-m):
                    col = derivative(q,odd,col)
                yield col

    n,r = rank_columns(columns())
    assert r==n,(a,s,t,d,j,p,odd,n,r)
    return n


def main():
    total = 0
    for data in ((4,3,1,2,2,0),(4,3,1,2,2,1),(4,3,1,2,3,0),
                 (4,4,1,2,2,0),(4,4,1,2,1,2),(4,4,1,3,2,1),
                 (4,4,2,3,3,0),(6,3,1,2,4,0),(5,4,1,3,3,1),
                 (5,5,1,4,2,1),(5,5,2,4,3,0)):
        sizes = []
        for odd in (0,1):
            n = test(*data,odd)
            sizes.append(n)
            total += n
        print('a,s,t,d,j,p',data,'full ranks',sizes)
    print('full column ranks modulo',P,'total columns',total)

    cases = 0
    for a in range(2,56):
        for t in range(1,10):
            for m in range(t+1):
                for w in range(m+1,a):
                    for v in range(m+1,w+1):
                        assert v*(a+t+1-v+m)-m*w>=a
                        cases += 1
    print('excluded diagonal tuples',cases)


if __name__=='__main__':
    main()
