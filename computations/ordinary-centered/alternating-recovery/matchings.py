"""Several receivers. Use labeled monomials to check every derivative and swap."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod, factorial, comb
from operators import add, sub, parity, powers, clean, weight, rank
assert __debug__


def all_matchings(a,g):
    for m in range(min(a,g)+1):
        for R in combinations(range(g),m):
            for P in permutations(range(a),m):
                yield tuple(zip(R,P))


def swap(row,i,j):
    r=list(row)
    r[i],r[j]=r[j],r[i]
    return tuple(r)


def ordinary(row,a,g,match):
    # The input row is an ordered product, initially independent of the receivers.
    # Differentiate once along every edge outside the matching.
    start=((0,)*len(row[0]),)*g+row
    z={start:1}
    for i,p in product(range(g),range(a)):
        if (i,p) in match:
            continue
        w=Counter()
        for s,t in z.items():
            for e in powers(len(row[0]),1):
                n=s[g+p][e.index(1)]
                if n:
                    L=list(s)
                    L[i]=add(L[i],e)
                    L[g+p]=sub(L[g+p],e)
                    w[tuple(L)]+=n*t
        z=w
    for i,p in match:
        z={swap(L,i,g+p):n for L,n in z.items()}
    low=sum(row[0])-g
    assert low==a-1 or not match
    assert all(tuple(map(sum,L))==(a,)*g+(low,)*a for L in z)
    return z


def grad(z,i,j):
    out=Counter()
    for row,w in z.items():
        n=row[i][j]
        if n:
            E=tuple(int(k==j) for k in range(len(row[i])))
            out[row[:i]+(sub(row[i],E),)+row[i+1:]]+=w*n
    return out


def orthogonal(G,a,g):
    # Coefficient of each wedge after wedging one receiver into all donors.
    for i in range(g):
        for j in range(len(next(iter(G))[0])):
            col=grad(G,i,j)
            out=Counter(col)
            for p in range(g,g+a):
                for row,c in col.items():
                    out[swap(row,i,p)]-=c
            assert not clean(out)


def gram(A,B):
    return sum(v*B[row]*prod(factorial(n) for r in row for n in r)
               for row,v in A.items() if row in B)


def labeled(a,g,h):
    c=a+g-1
    wt=tuple((a*c+h-1-i)//h for i in range(h))
    X=[M for M in combinations(powers(h,c),a) if weight(M)==wt]
    D=[]; B=[]
    ms=list(all_matchings(a,g))
    for M in X:
        total=Counter()
        straight=Counter()
        # The operator summed at each matching size intertwines donor permutations.
        # Expand on one ordered monomial, then alternate all low slots.
        for m in ms:
            for row,t in ordinary(M,a,g,m).items():
                if len(set(row[g:]))<a:
                    continue
                for p in permutations(range(a)):
                    key=row[:g]+tuple(row[g+j] for j in p)
                    total[key]+=parity(p)*t
                    if not m:
                        straight[key]+=parity(p)*t
        b=clean(total)
        assert b
        for i in range(1,g):
            assert all(b[swap(k,i-1,i)]==v for k,v in b.items())
        orthogonal(b,a,g)
        B.append(b)
        D.append(clean(straight))
    assert X and all(gram(v,w)==gram(D[j],B[i])
                     for i,v in enumerate(D) for j,w in enumerate(B))
    print("labeled",a,g,h,"weight",wt,"matchings",len(ms),
          "input",len(X),"rank D B",rank(D),rank(B),flush=True)


def symbolic(a,g):
    # Evaluate Q on F=prod L_p^c with independent generic linear forms.
    # Its variables are the scalar pairings L_p(w_j). Their exponent matrix
    # can also be read directly from the list of edges after the swaps.
    c=a+g-1
    d=a-1
    checked=[0,0]
    @cache
    def table(M):
        T=dict((p,i) for i,p in M)
        z=[[0]*(g+a) for _ in range(a)]
        for p in range(a):
            z[p][g+p]=c
            for i in range(g):
                if (i,p) not in M:
                    z[p][g+p]-=1
                    z[p][i]+=1
            for i,r in M:
                z[p][i],z[p][g+r]=z[p][g+r],z[p][i]
        t=prod(factorial(c)//factorial(d+(p in T)) for p in range(a))
        assert t*a**len(M)==(factorial(c)//factorial(d))**a
        for p in range(a):
            for j in range(a+g):
                if j<g:
                    expected=a if T.get(p)==j else int(j not in T.values())
                else:
                    r=j-g
                    expected=d if r==p and p not in T else int(r!=p and r in T)
                assert z[p][j]==expected
        return tuple(map(tuple,z)),t
    def derivative(M,i,p):
        z,t=table(M)
        t*=z[p][i]
        assert t
        u=list(z[p])
        u[i]-=1
        return z[:p]+(tuple(u),)+z[p+1:],t
    ms=list(all_matchings(a,g))
    for M in ms:
        table(M)
        for i in set(range(g))-set(dict(M)):
            for p in range(a):
                z,t=derivative(M,i,p)
                paired=p in dict(M).values()
                N=M if paired else tuple(sorted(M+((i,p),)))
                target=tuple(swap(v,i,g+p) for v in z),t
                assert target==derivative(N,i,p)
                checked[int(paired)]+=1
    print("pairing exponents",a,g,"matchings",len(ms),
          "paired derivatives and fixed terms",*checked,flush=True)


def threshold(a,g,k):
    return a-2*g+2 if k==1 else k*(a+2*g+1)-(3*g-1)*comb(k+1,2)+g-2


def profiles(a,g):
    c=a+g-1
    q=3*g-1
    count=[0,0]
    for r in combinations_with_replacement(range(c+1),a):
        single=r[0]<g
        h=g if single else q
        if r[0]>=h or any(r[i]+r[0]>=h*(i+1) for i in range(1,a)):
            continue
        if (single and r[-2]==c) or (not single and r[-1]==c):
            continue
        count[int(single)]+=1
        for k in range(1,a):
            p=threshold(a,g,k)
            assert k*(c+1)-sum(r[:k])>=p
            assert a*c-sum(r)+a-1>=p+2*a-1-2*k
    assert all(count)
    print("profiles",a,g,"counts by single transfer nonzero or zero",*count)


if __name__=="__main__":
    for a,g in [(3,2),(4,2),(6,3),(8,4),(4,5)]:
        symbolic(a,g)
    for case in [(3,2,3),(4,2,2),(3,3,2)]:
        labeled(*case)
    for a,g in [(4,2),(6,2),(6,3),(8,2),(8,3),(8,4)]:
        profiles(a,g)
