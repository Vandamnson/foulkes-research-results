"""Standalone two-row test with scalar counts for each target degree.

Use three X letters, one Z letter, two Y letters. The left side is
computed with the exterior correction and the even-row expansion of
a symmetric power of Sym^2 X. The right side counts binary weight-zero
monomials and their reflection-fixed subset. Each test fixes the
complete list of degrees above 3. Run with assertions enabled.
"""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from functools import cache

unit = {(0,0,0,0):1}


@cache
def monomials(p):
    return [(a,b,p-a-b,t) for a in range(p+1) for b in range(p-a+1)
            for t in range(p-1)]


@cache
def full_factor(p, n):
    return unit if not n else Counter(tuple(map(sum,zip(*w))) for w in
                                      combinations_with_replacement(monomials(p), n))


def multiply(A,B):
    C = Counter()
    for (a,b,c,t), v in A.items():
        for (i,j,k,u), w in B.items():
            C[a+i,b+j,c+k,t+u] += v*w
    return C


def exterior(e):
    XY = [(int(j==0),int(j==1),int(j==2),t) for j in range(3) for t in (0,1)]
    if e == 0:
        return unit
    return Counter(tuple(map(sum,zip(*w))) for w in combinations(XY,e))


def even_labels(n):
    for k in range(n//3+1):
        for j in range(k,(n-k)//2+1):
            yield (2*(n-j-k), 2*j, 2*k)


def lhs(ground,l,counts,V):
    high = unit
    for p,n in counts.items():
        high = multiply(high, full_factor(p,n))
    ans = Counter()
    for e in range(l+1):
        polynomial = multiply(multiply(full_factor(3,l-e), exterior(e)),high)
        for h,k,u in even_labels(ground+e):
            for (a,b,c,t),v in polynomial.items():
                r,s,m = h+2+a,k+1+b,u+c
                if r==s or r==m or s==m:
                    continue
                first,second,last = sorted((r,s,m),reverse=True)
                if second-1 < 3*V + last:
                    continue
                sign = (-1)**(e+(r<s)+(s<m)+(r<m))
                ans[first-2,second-1,last,t] += sign*v
    return ans


@cache
def torus_factor(p,n):
    # Characters record (weight, Z degree, Y1 exponent, 0).
    basis = [(a-b,c,t,0) for a,b,c,t in monomials(p) if p != 3 or min(a,b)==0]
    all_words = Counter()
    fixed = Counter()
    for word in combinations_with_replacement(basis,n):
        key = tuple(map(sum,zip(*word))) if word else (0,0,0,0)
        all_words[key] += 1
        if Counter(word)==Counter((-w,c,t,0) for w,c,t,_ in word):
            fixed[key] += 1
    return all_words,fixed


def rhs(ground,l,counts,V):
    degree = 2*ground+3*l+sum(p*n for p,n in counts.items())
    words = fixed = unit
    for p,n in [(3,l)]+list(counts.items()):
        A,B = torus_factor(p,n)
        words = multiply(words,A)
        fixed = multiply(fixed,B)
    ans = Counter()
    for (w,z,t,_), n in words.items():
        for u in range(z,degree//3+1,2):
            for h in range((degree-u+1)//2, degree-u+1):
                k = degree-u-h
                if k < 3*V+u:
                    break
                delta = h-k
                if abs(w) > delta or (w-delta)%2:
                    continue
                ans[h,k,u,t] += n+(-1)**h * fixed[w,z,t,0]
    assert all(x%2==0 for x in ans.values())
    return Counter({key:c//2 for key,c in ans.items()})


def schur_y(ans,V):
    result = Counter()
    for (a,b,c,t),m in ans.items():
        if 2*t>=V:
            result[a,b,c,t] += m - ans[a,b,c,t+1]
    assert all(m>=0 for m in result.values())
    return +result


def main():
    totals = Counter()
    for ground,l,profile in [(11,0,(4,)),(14,1,(4,)),(20,2,(4,)),
                              (21,1,(4,4)),(21,1,(4,5)),(19,0,(6,)),
                              (21,0,(5,5)),(21,2,(5,)),(21,3,(4,))]:
        V = l + sum(p-2 for p in profile)
        counts = Counter(profile)
        left = lhs(ground,l,counts,V)
        right = rhs(ground,l,counts,V)
        assert left==right, (left-right,right-left)
        x = schur_y(left,V)
        odd = sum(1 for a,b,c,t in x if a%2)
        totals.update(nonzero=len(x),odd=odd,multiplicities=sum(x.values()))
        print("ground",ground,"singleton",l,"profile",profile,
              "nonzero",len(x),"odd first part",odd,"sum",sum(x.values()))
    print("totals",dict(totals))


if __name__ == "__main__":
    main()
