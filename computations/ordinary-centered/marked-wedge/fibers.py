"""Check the bundle-section character by setting an auxiliary root at an occupied site."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,combinations_with_replacement as multisets
from descent import K,insert,weights,P

@cache
def power(c,k,alt=False):
    choose=combinations if alt else multisets
    return Counter(c*k-2*sum(I) for I in choose(range(c+1),k))

def tensor(*args):
    out={0:1}
    for A in args:
        B=Counter()
        for i,v in out.items():
            for j,w in A.items():B[i+j]+=v*w
        out=B
    return out

def formula(s,h,d,p,M):
    char=Counter()
    for k in range(s+1):
        old=Counter({(s-k)*h-p-2*j:v for j,v in weights(s-k,h,p).items()})
        if not old:continue
        for j in range(k+1):
            piece=tensor(old,power(h,j,True),power(h+d,k-j),power(d,M-s+k-j))
            for w,v in piece.items():char[w]+=(-1)**j*v
    return +char if all(v>=0 for v in char.values()) else None

def restrict(Z,I):
    C=Counter()
    # A symmetric monomial for the d roots. The distinguished one
    # receives exponent i in I with relative multiplicity count(i).
    for i,f in Counter(I).items():
        J=list(I)
        J.remove(i)
        for (A,R,U),z in Z.items():
            for k in range(len(A)):
                T=R[:k]+(R[k]+i,)+R[k+1:]
                C[A,k,T,U,tuple(J)]+=f*z
    return {a:v%P for a,v in C.items() if v%P}

def test(s,h,d,p,M):
    grades=defaultdict(list)
    c=h+d
    for w,cols in K(s,c,p).items():
        for I in multisets(range(M+1),d):
            wt=s*c-p+d*M-2*(w+sum(I))
            if wt>=0:grades[wt].append((I,cols))
    got=Counter()
    for w,X in grades.items():
        basis={}
        for I,cols in X:
            for Z in cols:
                if not insert(basis,restrict(Z,I)):got[w]+=1
        if w and got[w]:got[-w]=got[w]
    expected=formula(s,h,d,p,M)
    assert got==expected,(s,h,d,p,M,got,expected)
    print(s,h,d,p,M,sum(got.values()),got.get(0,0)-got.get(2,0))

if __name__=='__main__':
    print("modulus",P)
    print("old final-degree inserted marks twist dimension trivial-multiplicity")
    for s,h,d,last in [(3,3,1,4),(3,3,2,4),(3,2,3,2),(4,3,1,3),(4,2,2,2)]:
        for p in range(1,last+1):
            for M in (s,s+h):test(s,h,d,p,M)
