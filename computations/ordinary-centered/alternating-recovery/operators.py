"""Exterior powers in (7), checked without forming any inverse transfer."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import factorial, prod
assert __debug__


@cache
def powers(n,d):
    if n==1:
        return ((d,),)
    return tuple((i,)+t for i in range(d+1) for t in powers(n-1,d-i))


def add(p,q):
    return tuple(x+y for x,y in zip(p,q))


def sub(p,q):
    return tuple(x-y for x,y in zip(p,q))


def weight(M):
    return tuple(map(sum,zip(*M)))


def parity(M):
    return (-1)**sum(x>y for i,x in enumerate(M) for y in M[i+1:])


def clean(c):
    return {m:t for m,t in c.items() if t}


def rank(cols,p=None):
    if p:
        assert p==10009 and all(p%i for i in range(2,101))
    piv={}
    for col in cols:
        v=clean({i:c%p if p else Fraction(c) for i,c in col.items()})
        while v:
            i=min(v)
            c=v[i]
            if i not in piv:
                piv[i]={j:(x*pow(c,-1,p))%p if p else x/c for j,x in v.items()}
                break
            for j,x in piv[i].items():
                y=v.get(j,0)-x*c
                if p:
                    y%=p
                if y:
                    v[j]=y
                else:
                    v.pop(j,None)
    return len(piv)


@cache
def steps(m,q):
    if q==0:
        return (((0,)*len(m),m,1),)
    r=Counter()
    for e in powers(len(m),1):
        i=e.index(1)
        if m[i]:
            for z,u,c in steps(sub(m,e),q-1):
                r[add(z,e),u]+=m[i]*c
    return tuple((z,u,c) for (z,u),c in r.items())


@cache
def extract(M,q=1):
    ans=Counter()
    for word in product(*(steps(m,q) for m in M)):
        z,u,c=zip(*word)
        if len(set(u))==len(M):
            ans[weight(z),tuple(sorted(u))]+=parity(u)*prod(c)
    return clean(ans)


def corrected(M):
    ans=Counter(extract(M))
    for i,f in enumerate(M):
        for (u,rest),c in extract(M[:i]+M[i+1:]).items():
            if u not in rest:
                N=(u,)+rest
                ans[f,tuple(sorted(N))]+=(-1)**i*parity(N)*c
    return clean(ans)


def collapse(G):
    # Put the first low slot equal to the receiver.
    ans=Counter()
    for (u,M),c in G.items():
        for i,v in enumerate(M):
            ans[add(u,v),M[:i]+M[i+1:]]+=(-1)**i*c
    return clean(ans)


def grad_alt(G):
    ans=Counter()
    for (u,M),c in G.items():
        for e in powers(len(u),1):
            r=u[e.index(1)]
            p=sub(u,e)
            if r and p not in M:
                S=(p,)+M
                ans[e,tuple(sorted(S))]+=r*parity(S)*c
    return clean(ans)


def mark(e,T):
    return {(add(e,v),T[:i]+T[i+1:]):(-1)**i for i,v in enumerate(T)}


def further(G):
    r=Counter()
    for (u,M),c in G.items():
        for (v,N),x in extract(M).items():
            r[add(u,v),N]+=c*x
    return clean(r)


def restore(C):
    # The sum over i of E_i prod_{j!=i} E_{ij} C_i, where C_i is
    # the collision of D at slot i. Coefficient of an alternating word.
    r=Counter()
    for (u,M),c in C.items():
        for (t,N),b in extract(M).items():
            for e,v,w in steps(t,1):
                if v not in N:
                    S=(v,)+N
                    r[add(u,e),tuple(sorted(S))]+=c*b*w*parity(S)
    return clean(r)


@cache
def met(u,M):
    return prod(factorial(t) for m in (u,)+M for t in m)


def dot(A,B):
    return sum(c*B.get(i,0)*met(*i) for i,c in A.items())


def check(a,h):
    wt=tuple((a*a+h-1-i)//h for i in range(h))
    X=[M for M in combinations(powers(h,a),a) if weight(M)==wt]
    J=[mark(sub(wt,weight(T)),T) for T in combinations(powers(h,a-1),a+1)
       if min(sub(wt,weight(T)))>=0]
    assert all(not collapse(col) for col in J)
    D=[]; B=[]; D2=[]
    for M in X:
        g=extract(M)
        b=corrected(M)
        z=extract(M,2)
        assert not grad_alt(b)
        assert further(g)==z
        error=Counter(further(b))
        error.subtract(z)
        assert clean({i:a*t for i,t in error.items()})==restore(collapse(g))
        D.append(g); B.append(b); D2.append(z)
    p=10009 if len(X)>50 else None
    assert rank(B,p)==rank(D,p)==len(X)
    assert rank(J,p)==len(J)
    r=rank(D2,p)
    print("a",a,"letters",h,"weight",wt,"mod 10009" if p else "rational",
          "J",len(J),"X, D, B",len(X),"D2 rank",r,flush=True)
    if not p:
        U=[{j:dot(v,w) for j,v in enumerate(D)} for w in B]
        assert all(U[i][j]==U[j][i] for i in range(len(X)) for j in range(i))
        print("  D*B nullity",len(X)-rank(U),"loss modulo J for D",len(X)+len(J)-rank(J+D))
        if a==4 and h==3:
            assert rank(U)==41 and len(X)==43 and r<len(X)


def short_shapes():
    wt=Counter(weight(M) for M in combinations(powers(3,4),4))
    out={}
    for t in sorted(wt):
        if max(t)>=8 or t!=tuple(sorted(t,reverse=True)):
            continue
        r=sum(parity(p)*wt[tuple(v+p[i]-i for i,v in enumerate(t))]
              for p in permutations(range(3)))
        if r:
            out[t]=r
    assert out=={(7,5,4):1,(7,6,3):1}
    print("a 4, three letters, first row below 8",out)


if __name__=="__main__":
    for a,h in [(3,2),(3,3),(4,3),(4,4),(5,3)]:
        check(a,h)
    short_shapes()
