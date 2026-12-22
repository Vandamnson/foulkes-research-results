"""Independent Schur recursion via Newton's identity and shifted exponents."""
from functools import cache
assert __debug__

def predecessors(x,j,q):
    # x is lambda + staircase in strictly descending order.
    # Within each residue mod j require x_i >= y_i > x_next.
    last={}
    bounds=[]
    for a in reversed(x):
        b=last.get(a%j,-1)
        bounds.append((a-b-1)//j)
        last[a%j]=a
    bounds.reverse()
    left=[0]
    for b in reversed(bounds):left.append(left[-1]+b)
    def walk(i,k,L):
        if i==len(x):
            if k==0:
                inv=sum(a<b for h,a in enumerate(L) for b in L[h+1:])
                yield (-1)**inv,tuple(sorted(L,reverse=True))
            return
        for c in range(max(0,k-left[len(x)-i-1]),min(k,bounds[i])+1):
            yield from walk(i+1,k-c,L+(x[i]-j*c,))
    yield from walk(0,q,())

@cache
def schur(x,q):
    n=len(x)
    m,r=divmod(sum(x)-n*(n-1)//2,q)
    assert r==0
    if not m:return 1
    if m==1:return int(x[0]==q+n-1)
    total=sum(sign*schur(y,q) for j in range(1,m+1)
              for sign,y in predecessors(x,j,q))
    v,r=divmod(total,m)
    assert not r and v>=0
    return v

def coeff(lam,q):
    return schur(tuple(a+len(lam)-i-1 for i,a in enumerate(lam)),q)

if __name__=='__main__':
    for lam in [(4,4,1),(6,6),(4,4,4),(6,6,6),(8,8,2),(8,8,4),(8,4)]:
        q=5 if lam==(8,8,4) else 3
        assert coeff(lam,q)==1
    print('seven block coefficients verified',flush=True)
    lam=(14,8,8,8,8,8)
    S,T=coeff(lam,9),coeff(lam,6)
    print('a 6 b 9',lam,S,T,flush=True)
    assert (S,T)==(1,20)
    for c in (0,1,2):
        lam=(10+c,)+(10,)*5+(10-c,)
        S,T=coeff(lam,10),coeff(lam,7)
        print('a 7 b 10',lam,S,T,flush=True)
        assert S<=T
