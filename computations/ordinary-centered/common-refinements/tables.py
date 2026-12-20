"""Direct checks on intersection tables, by grouping with respect to one endpoint."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial, prod

assert __debug__


def multiply(f, g):
    z = Counter()
    for (i,j), c in f.items():
        for (k,l), d in g.items():
            z[i+k,j+l] += c*d
    return Counter({k:v for k,v in z.items() if v})


@cache
def cell(a, n, signed):
    # Choose the cycle containing the first label. Include each cyclic order.
    if not n:
        return Counter({(0,0):1})
    z = Counter()
    for j in range(1,n+1):
        w = Counter()
        if signed:
            w[0,0] = (-1)**(j-1)*factorial(j-1)
            if j == a-1:
                w[0,1] = 1
        elif j < a:
            w[0,0] = factorial(j-1)
        if j == a:
            w[1,0] = 1
        for k,c in multiply(w,cell(a,n-j,signed)).items():
            z[k] += comb(n-1,j-1)*c
    return z


@cache
def matrix_value(a, entries, signed):
    z = Counter({(0,0):1})
    for n in entries:
        z = multiply(z,cell(a,n,signed))
    return z


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for v in range(n+1):
            for rest in compositions(n-v,k-1):
                yield (v,)+rest


def tables(a,b):
    # Unordered output columns, ordered input rows.
    options = list(compositions(a,a))

    def rec(rem, first):
        if not any(rem):
            yield ()
            return
        if sum(rem)==a:
            if rem >= options[first]:
                yield (rem,)
            return
        for k in range(first,len(options)):
            col = options[k]
            if col[0] > rem[0]:
                break
            left = tuple(i-j for i,j in zip(rem,col))
            if min(left) >= 0:
                for rest in rec(left,k):
                    yield (col,)+rest

    yield from rec((b,)*a,0)


def top(a,b,l):
    return tuple(sorted([tuple(a*int(i==j) for i in range(a))
                         for j in range(a)]*l+[(1,)*a]*(b-l*a)))


def swaps(T):
    # Choose letters in the original whole blocks before exchanging them.
    a = len(T[0])
    z = Counter()
    indices = [i for i,u in enumerate(T) if a in u]
    for i,j in combinations(indices,2):
        x, y = T[i].index(a), T[j].index(a)
        if x == y:
            continue
        A = [list(u) for u in T]
        A[i][x] -= 1
        A[i][y] += 1
        A[j][x] += 1
        A[j][y] -= 1
        z[tuple(sorted(map(tuple,A)))] += a*a
    return z


def orders(t):
    return factorial(len(t))//prod(factorial(k) for k in Counter(t).values())


def size(t):
    # Number of output partitions of this table for a fixed input.
    a,b = len(t[0]),len(t)
    return factorial(b)**a * orders(t)//(factorial(b)*prod(factorial(v) for u in t for v in u))


@cache
def arrangements(col):
    return tuple(sorted(set(permutations(tuple(i for i,v in enumerate(col)
                                                 for _ in range(v))))))


def cross(allowed):
    # Assign the letters of every column bijectively to the other input blocks.
    # Sum over ordered target blocks. For a fixed final table A the missing
    # factor is prod(A_ij!)/b!, unchanged by transposing A.
    z = Counter()
    for t,c in allowed.items():
        a = len(t[0])
        coefficient = orders(t)*c
        for choices in product(*(arrangements(u) for u in t)):
            A = [[0]*a for _ in range(a)]
            for assignment in choices:
                for i,j in enumerate(assignment):
                    A[i][j] += 1
            z[tuple(map(tuple,A))] += coefficient
    assert all(z[tuple(zip(*m))] == c for m,c in z.items())
    return len(z)


def check(a,b):
    h,r = divmod(b,a)
    top_tables = {l:top(a,b,l) for l in range(1,h+1)}
    exchange = {}
    for l,T in top_tables.items():
        w = swaps(T)
        assert sum(w.values()) == comb(a,2)*(l*a)**2
        exchange[l] = {t:divmod(c*size(T),size(t)) for t,c in w.items()}
        assert all(v == (1,0) for v in exchange[l].values())
    seen = {l:Counter() for l in top_tables}
    split = set()
    count = total = 0
    for t in tables(a,b):
        count += 1
        total += size(t)
        entries = tuple(sorted(x for u in t for x in u if x>=2))
        z = matrix_value(a,entries,True)
        for l,T in top_tables.items():
            p = l*a
            assert z[p,0] == int(t==T)
            e = z[p-2,2]-comb(p,2)*a*a*int(t==T)
            assert e == int(t in exchange[l])
            if e:
                seen[l][t] = e
        if r == 1:
            z = matrix_value(a,entries,False)
            assert z[a*h,0] == int(t==top_tables[h])
            if z[a*h-1,0] and t != top_tables[h]:
                full = [sum(u[i]==a for u in t) for i in range(a)]
                assert sorted(full) == [h-1]+[h]*(a-1)
                i = full.index(h-1)
                j,k = sorted(u[i] for u in t if max(u)<a)
                assert j>=2 and j+k==a+1 and z[a*h-1,0]==factorial(j)*factorial(k)
                split.add(j)
    assert total == factorial(a*b)//(factorial(a)**b*factorial(b))
    if r == 1:
        assert split == set(range(2,(a+1)//2+1))
    for l,T in top_tables.items():
        assert set(seen[l]) == set(exchange[l])
        print((a,b,l), count, total, cross({T:1}), cross(seen[l]), sorted(split))


if __name__ == "__main__":
    print("(a,b,l)  tables  outputs  supports of C*T and C*E  splits if b=ha+1")
    for pair in [(3,3),(3,4),(3,5),(3,6),(3,7),(4,5),(4,6),(5,6)]:
        check(*pair)
