"""Exact centered SL2 checks for small radii and three heights (j,k,1).

All Laurent polynomials are dictionaries in q^(1/2).  No evaluation,
rounding, degree cutoff or modular reduction is used for the binary
variable. The direct calculation enumerates the seven nonempty classes.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import permutations, product
import sys

ONE = {0: 1}


def plus(*terms):
    z = defaultdict(int)
    for p in terms:
        for i, a in p.items():
            z[i] += a
    return {i:a for i,a in z.items() if a}


def neg(p):
    return {i:-a for i,a in p.items()}


def mul(*terms):
    z = ONE
    for p in terms:
        t = defaultdict(int)
        for i,a in z.items():
            for j,b in p.items():
                t[i+j] += a*b
        z = {i:a for i,a in t.items() if a}
    return z


@cache
def bracket(n):
    return {i: (1 if n>0 else -1) for i in range(1-abs(n),abs(n),2)}


@cache
def G(n,k):
    # Centered Pascal recursion.
    if not 0 <= k <= n:
        return {}
    if not k or k==n:
        return ONE
    return plus({i-k:a for i,a in G(n-1,k).items()},
                {i+n-k:a for i,a in G(n-1,k-1).items()})


@cache
def A(J,K,I,c):
    if not J>=K>=1 or not 0<=I<=J+K:
        return {}
    if c==1:
        p = bracket(J-K+1)
        return neg(p) if (J+K-I)%2 else p
    if not 2<=c<=K:
        return {}
    H = lambda r: G(c+r,r)
    schur = plus(mul(H(J-c),H(K-c)),neg(mul(H(J-c+1),H(K-c-1))))
    return mul(G(c-2,J+K-I),schur)


def coefficients(j,k,I):
    z = defaultdict(list)
    for c in range(1,k+2):
        for h,J,K in [(1,j,k),(2,j-1,k),(2,j,k-1),(3,j-1,k-1)]:
            a = A(J,K,I-1,c)
            z[c].append(mul(bracket(c+h),a))
            z[c+1].append(mul(bracket(I-c-h),a))
        z[c].extend([neg(mul(bracket(2),A(j,k,I,c))),
                     neg(A(j+1,k,I,c)),neg(A(j,k+1,I,c))])
    return {c:p for c,terms in z.items() if (p:=plus(*terms))}


def genuine(p):
    return all(p.get(i,0)==p.get(-i,0) and
               p.get(i,0)>=p.get(i+2,0) for i in range(max(map(abs,p),default=0)+1))


def direct(m,caps):
    # In each class enumerate individual binary weights, using each once
    # for odd classes and with unrestricted repetitions for even classes.
    d = len(caps)
    start = (0,)*(d+1)
    rows = {start:ONE}
    for col in product(range(2),repeat=d):
        h = sum(col)
        if not h:
            continue
        step = (1,)+col
        for weight in range(h-m,m-h+1,2):
            # One in-place geometric or exterior multiplication, in
            # increasing or decreasing outer degree respectively.
            for I in range(sum(caps)-1,-1,-1) if h%2 else range(sum(caps)):
                for key in [k for k in rows if k[0]==I]:
                    dst = tuple(x+y for x,y in zip(key,step))
                    if any(x>lim for x,lim in zip(dst[1:],caps)):
                        continue
                    term = {i+weight:a for i,a in rows[key].items()}
                    rows[dst] = plus(rows.get(dst,{}),term)
    # All-small cross division. Divide each linear factor geometrically.
    for i,lim in enumerate(caps,1):
        for weight in (-1,1):
            for e in range(lim):
                for key in [k for k in rows if k[i]==e]:
                    dst = key[:i]+(e+1,)+key[i+1:]
                    term = {a+weight:-b for a,b in rows[key].items()}
                    rows[dst] = plus(rows.get(dst,{}),term)
    return rows


@cache
def shifts(lam):
    ans = []
    for p in permutations(range(len(lam))):
        dst = tuple(x+y-i for i,(x,y) in enumerate(zip(lam,p)))
        sign = (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        ans.append((dst,sign))
    return ans


def extract(rows,lam,I):
    return plus(*(p if sign>0 else neg(p) for dst,sign in shifts(lam)
                  if (p:=rows.get((I,)+dst))))


def run(limit=10, direct_limit=6, mmax=10):
    assert 2<=direct_limit<=limit and mmax>=3
    count = Counter()
    coef = {}
    for j in range(2,limit+1):
        for k in range(2,j+1):
            for I in range(1,j+k+2):
                row = coefficients(j,k,I)
                coef[j,k,I] = row
                assert all(c<=I for c in row), (j,k,I,row)
                for c,p in row.items():
                    if j==k and I==j+2 and c==j:
                        assert p==neg(bracket(2)), (j,k,I,c,p)
                        count['exceptional coefficients'] += 1
                    else:
                        assert genuine(p), (j,k,I,c,p)
                        count['nonzero genuine coefficients'] += 1
                count['three-column slices checked for signs'] += 1
    assert count['exceptional coefficients']==limit-1
    for m in range(3,mmax+1):
        for d in (2,3):
            caps = (direct_limit+2,direct_limit+1,1)[:d]
            rows = direct(m,caps)
            for j in range(1,direct_limit+(d==2)+1):
                for k in range(1,j+1):
                    if d==3 and k<2:
                        continue
                    lam = (j,k,1)[:d]
                    for I in range(sum(lam)+1):
                        got = extract(rows,lam,I)
                        if d==2:
                            row = {c:A(j,k,I,c) for c in range(1,k+1)}
                        else:
                            row = coef.get((j,k,I),{})
                        want = plus(*(mul(p,G(m+c,I)) for c,p in row.items()))
                        assert got==want,(m,lam,I,got,want)
                        count[f'{d}-column direct identities'] += 1
    print('sign range 2 <= k <= j <=',limit)
    print('direct range 3 <= m <=',mmax,'three-column j <=',direct_limit,
          'two-column J <=',direct_limit+1)
    for k,v in count.items():
        print(k,v)


if __name__=='__main__':
    run(*map(int,sys.argv[1:]))
