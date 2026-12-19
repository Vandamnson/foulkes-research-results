"""Integer checks for Transfers.md, including the full outer average."""
from collections import defaultdict, Counter
from functools import cache
from itertools import permutations, combinations, product
from math import factorial, comb, isqrt


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def schedule(k):
    M = next(p for p in range(k+1,2*k)
             if all(p % i for i in range(2,isqrt(p)+1))) - 1
    lists = []
    for batch,h in enumerate(((k+1)//2, k//2)):
        b = 2*batch*M
        line = list(range(b,b+k))+list(range(b+M,b+M+2*(h-1)))
        for i in range(h):
            lists.append(line[2*i:2*i+k])
    return M,lists


def check_schedules():
    positions = 0
    for k in range(2,202):
        M,lists = schedule(k)
        n = 4*M
        assert k <= M < 2*k and M % 2 == 0 and len(lists) == k
        uses = defaultdict(set)
        for v,row in enumerate(lists):
            assert len(set(row)) == len(row) == k
            for i,u in enumerate(row):
                assert 0<=u<n
                prev = len(uses[u])
                assert prev <= (k-1-i)//2
                # D = L+k-1, current receiver degree L+i
                assert k-1-prev>i if i<k-1 else prev==0
                uses[u].add(v)
                positions += 1
            assert 2*(k-v-1)+len(uses)+1 <= n
        for b in range(4):
            chain = sorted((uses[u] for u in range(b*M,(b+1)*M)),key=len)
            assert all(x <= y for x,y in zip(chain,chain[1:]))
    print('200 gap schedules, verified transfer positions',positions)


def det_power(m):
    """Expand det^m, keeping exact integer coefficients in base m+1."""
    unit = [(m+1)**i for i in range(m*m)]
    det = [(sum(unit[i*m+j] for i,j in enumerate(p)),sign(p))
           for p in permutations(range(m))]
    ans = {0:1}
    for _ in range(m):
        new = defaultdict(int)
        for x,c in ans.items():
            for y,s in det:
                new[x+y] += c*s
        ans = {x:c for x,c in new.items() if c}
    return ans,unit


def check_selectors():
    for m in (2,4):
        ans,unit = det_power(m)
        top = sum(unit)
        coeff = ans[top]
        assert coeff%(m+1) == pow(factorial(m),m,m+1)
        print('size',m,'squarefree coefficient',coeff)
        for k in range(max(m-1,2),m+1):
            M,lists = schedule(k)
            assert M==m
            # Terms of det^m have base-(m+1) digits. Bottom rows are
            # fixed at exponent one. Test every binary Taylor support
            # with the correct column sums, before imposing row sums.
            for b in range(4):
                masks = [{v for v,row in enumerate(lists) if b*m+i in row}
                         for i in range(m)]
                choices = [list(combinations(range(k),len(A))) for A in masks]
                hits = 0
                for h in product(*choices):
                    z = top
                    for i,mask in enumerate(masks):
                        for v in h[i]:
                            z -= unit[v*m+i]
                        for v in mask:
                            z += unit[v*m+i]
                    val = ans.get(z,0)
                    for i,mask in enumerate(masks):
                        for v in mask:
                            val *= (z//unit[v*m+i])%(m+1)
                    expected = all(set(x)==y for x,y in zip(h,masks))
                    assert val == coeff*expected
                    hits += expected
                assert hits == 1
                print('gap',k,'block',b,'Taylor supports',len(list(product(*choices))),
                      'surviving',hits)


# In Z[A]/(A_vi^2), keep the squarefree terms of each product.
def mul(f,g):
    out = defaultdict(int)
    for a,x in f.items():
        for b,y in g.items():
            if not a&b:
                out[a|b] += x*y
    return {a:x for a,x in out.items() if x}


def full_average():
    """a=5,b=7,t=6. Det(X)=1 and first row of X all ones.
    F=product_i X[0,i]. Compute B GF on all permutations of
    [I|A^t] in the X-basis. Each Cramer bracket is a 5 by 5 minor.
    """
    @cache
    def bracket(cols):
        # Expand the ordered minor on its unit columns.
        missing = sorted(set(range(5))-set(cols))
        extra = [i for i in cols if i>=5]
        result = {}
        for p in permutations(missing):
            match = dict(zip(extra,p))
            order = [match.get(i,i) for i in cols]
            result[sum(1<<(5*(i-5)+j) for i,j in match.items())] = sign(order)
        return result
    linear = [{0:1} for _ in range(5)]
    linear += [{1<<(5*i+j):1 for j in range(5)} for i in range(2)]
    # Q = -det^2/2 per block, differentiated on both columns in
    # the specified row. P is the product of six individual entries.
    cases = Counter()
    for pi in permutations(range(7)):
        f = {0:1}
        for row,col in [(1,0),(1,1),(0,2),(0,3),(0,4),(1,4)]:
            cols = list(pi[:5])
            cols[col] = pi[5+row]
            f = mul(f,bracket(tuple(cols)))
        for j in (4,5,5,6,6):
            f = mul(f,linear[pi[j]])
        extracted = f.get((1<<10)-1,0)
        preserved = set(pi[5:]) == {5,6}
        cases[preserved,extracted] += 1
        assert extracted == (4 if preserved else 0)
    assert cases[True,4] == factorial(5)*2
    print('full average (roles preserved, coefficient) counts',sorted(cases.items()))
    print('normalized coefficient 4 /',comb(7,2))


if __name__ == '__main__':
    assert __debug__
    check_schedules()
    check_selectors()
    full_average()

