"""Apply the original derivative to the proposed inverse in binary coordinates."""
from fractions import Fraction
from math import comb,factorial
from itertools import combinations
from forms import wedge,parity,clean,Counter
from ranks import extract,mark
assert __debug__


def comp(A,N):
    v=Counter()
    for b,t in A.items():
        c=tuple(x for x in range(N) if x not in b)
        v[c]+=t*parity(b+c)
    return clean(v)


def uncomp(A,N):
    v=comp(A,N)
    return {b:t*(-1)**(len(b)*(N-len(b))) for b,t in v.items()}


def pair(a,s,L):
    # Polynomial in x,y from (6), keyed by the two exponents of x1,y1.
    d=a-1
    v=Counter()
    if a%2:
        for i in range(a+1):
            v[a-i,i]+=(-1)**i*comb(a,i)*s[L]
    else:
        c=(-s[1],s[0])
        for i in range(a):
            for b in range(2):
                for p,q in ((L,b),(b,L)):
                    v[d-i+(p==0),i+(q==0)]+=(-1)**i*comb(d,i)*c[b]
    # Evaluate dual coordinates on [x,-]^a.
    z=lambda i:(-1)**(a-i)*comb(a,i)
    assert all(v[j,i]==-c for (i,j),c in list(v.items()))
    return {(i,j):Fraction(c,z(i)*z(j)) for (i,j),c in v.items() if i<j and c}


def pull(A,a,s):
    # Transpose of the directional derivative, exterior power.
    v=Counter()
    for M,c in A.items():
        r={():c}
        for i in M:
            r=wedge(r,{(i,):(a-i)*s[0],(i+1,):(i+1)*s[1]})
        v.update(r)
    return clean(v)


def deriv(A,a,s):
    v=Counter()
    for M,c in A.items():
        r={():c}
        for i in M:
            r=wedge(r,{(i,):(a-i)*s[0],(i-1,):i*s[1]})
        v.update(r)
    return clean(v)


def test(a,m,s,L,M):
    K=pair(a,s,L)
    beta=comp({M:1},a)
    gamma=wedge(K,pull(beta,a,s))
    cand=uncomp(gamma,a+1)
    v=deriv(cand,a,s)
    want={M[:i]+M[i+1:]:factorial(a-1)*(-1)**i*s[L]*s[0]**(a-1-b)*s[1]**b
          for i,b in enumerate(M)}
    assert len(M)==a-m+1 and v==clean(want),(a,m,s,L,M,v,want)


def check(a):
    n=0
    for m in range(1,a+1):
        for M in combinations(range(a),a-m+1):
            for L in range(2):
                for s in [(1,i) for i in range(a+1)]:
                    test(a,m,s,L,M)
                    n+=1
    print('a',a,'inverse evaluations',n,'profiles 1 through',a,flush=True)


def mismatch(a):
    d=a-1
    P=tuple((d-i,i,0) for i in range(a))
    R=tuple((a-i,i,0) for i in range(a+1))
    for j in range(a):
        f=(d-j,j,1)
        F=Counter()
        for h in range((a+1)//2):
            b=tuple(r for i,r in enumerate(R) if i not in (h,a-h))+(f,)
            for key,c in extract(b).items():
                F[key]+=Fraction(c*(-1)**h,factorial(d)*comb(a,h))
        G=Counter()
        for k in range(2):
            if not f[k]:continue
            e=(int(k==0),int(k==1),0)
            b=P+(tuple(t-u for t,u in zip(f,e)),)
            for key,c in mark(e,tuple(sorted(b))).items():
                G[key]+=parity(b)*c*f[k]
        actual=clean(F)
        rel=clean(G)
        high=(f,tuple(sorted(P)))
        assert actual.pop(high)==(-1)**d*parity(P)
        assert rel.pop(high)==(-1)**a*d*parity(P)
        assert actual==rel and all(not u[2] for u,B in actual)
    print('a',a,'checked',a,'binary monomials, high z coefficients',(-1)**d,(-1)**a*d)


if __name__=='__main__':
    for a in range(2,9):check(a)
    for a in range(3,12,2):mismatch(a)
