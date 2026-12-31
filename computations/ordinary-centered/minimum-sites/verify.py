"""Integer checks for the splitting and exterior remainder bounds."""
from branch import cache, Counter, monomials, partitions, add, coefficient, pleth, product
from itertools import product as cartesian
from math import comb

def put(D,A,scale=1):
    for w,v in A.items():
        D[w]+=v*scale
    return D

@cache
def schur(lam):
    if not lam:
        return {():1}
    out=Counter()
    for mu in cartesian(*(range(y,x+1) for x,y in zip(lam,lam[1:]))):
        for a,b in schur(mu).items():
            out[a+(sum(lam)-sum(mu),)]+=b
    return out

@cache
def exterior(n,c,r):
    if not n:return {(0,)*r:1}
    D=Counter()
    for s in range(1,n+1):
        for v in monomials(c,r):
            w=tuple(x*s for x in v)
            for u,m in exterior(n-s,c,r).items():
                D[add(w,u)]+=(-1)**(s-1)*m
    assert all(v%n==0 and v>=0 for v in D.values())
    return {v:m//n for v,m in D.items() if m}

@cache
def shifted(n,c,t,r):
    if t>r or n>t:return {}
    out=Counter()
    E=exterior(n,c,r)
    for lam in partitions(n*c,r):
        m=coefficient(E,lam)
        if not m:continue
        assert sum(x>0 for x in lam)<=n
        beta=tuple(x+int(j<t) for j,x in enumerate(lam))
        put(out,schur(beta),m)
    return out

def splitting(r,n,k,t):
    D=Counter()
    for j in range(min(t,n)+1):
        top=product(pleth(n-j,k,r),shifted(j,k,t,r))
        put(D,top,(-1)**(t-j))
    put(D,shifted(n,k-1,n+t,r),-((-1)**t))
    count=Counter()
    for a in partitions(n*k+t,r):
        value=coefficient(D,a)
        assert 0<=value<=coefficient(top,a), (r,n,k,t,a,value)
        length=sum(x>0 for x in a)
        assert not value or t<=length<n
        if t==0:
            assert value==coefficient(pleth(n,k,r),a)*int(length<n)
        if k==1 and n>=2:
            claimed=int(t<=n-2 and tuple(x for x in a if x)==(n-t,)+(2,)*t)
            assert value==claimed
        count['tested']+=1;count['positive']+=value>0
    return count

def truncate(X,D):
    return {a:b for a,b in X.items() if sum(a)<=D and b}

def multiply(X,Y,D):
    out=Counter()
    groups={}
    for w,m in Y.items():groups.setdefault(sum(w),[]).append((w,m))
    for a,b in X.items():
        for n,members in groups.items():
            if n+sum(a)>D:continue
            for w,m in members:out[add(a,w)]+=b*m
    return out

def powers(r,D,J,sign):
    seq=range(1,D+1) if sign==1 else range(D,0,-1)
    S=[Counter() for _ in range(J+1)]
    S[0][(0,)*r]=1
    history={}
    for t in seq:
        for v in monomials(t,r):
            for j in (range(1,J+1) if sign==1 else range(J,0,-1)):
                for a,b in S[j-1].items():
                    if sum(a)+t<=D:S[j][add(a,v)]+=b
        if t<=J+1:history[t]=[dict(U) for U in S]
    history[D]=[dict(U) for U in S] if sign==1 else history.get(D,[])
    return history

def difference(A,B):
    return put(Counter(A),B,-1)

def bounds(r,D,J):
    H=powers(r,D,J,1); E=powers(r,D,J,-1)
    K={w:(-1)**sum(w) for w in cartesian((0,1),repeat=r)}
    G=[multiply(X,K,D) for X in H[D]]
    out=Counter()
    for i in range(3,J+1):
        for j in range(2,i):
            F=multiply(difference(H[j][i],H[j-1][i]),K,D)
            T=multiply(difference(H[i][j],H[i-1][j]),K,D)
            M=difference(F,T)
            R=[]
            for k in range(1,i+1):
                A=multiply(difference(E[j][k],E[j+1][k]),G[i-k],D)
                if k<=j:
                    put(A,multiply(difference(E[i][k],E[i+1][k]),G[j-k],D),-1)
                R.append(A)
            for d in range(1,D+1):
                for lam in partitions(d,r):
                    if d+lam[0]>(i-1)*(j-1)+1:continue
                    value=coefficient(M,lam);Z=0
                    out['tested']+=1
                    for k,A in enumerate(R,1):
                        a=coefficient(A,lam)
                        assert a>=0
                        Z+=(-1)**(k-1)*a
                        assert (-1)**k*(value-Z)>=0,(i,j,lam,k,value,Z)
                        if a:out['nonzero R'+str(k)]+=1
                    assert Z==value
    return out

if __name__=='__main__':
    from branch import coefficient
    total=Counter()
    for r,nmax,kmax in [(3,6,4),(4,5,3),(5,4,2)]:
        for n in range(1,nmax+1):
            for k in range(1,kmax+1):
                for t in range(r+1):
                    total+=splitting(r,n,k,t)
        print('minimum-degree splitting through rank',r,dict(total),flush=True)
    for args in [(2,32,8),(3,18,7)]:
        print('exterior remainders',args,dict(bounds(*args)),flush=True)
