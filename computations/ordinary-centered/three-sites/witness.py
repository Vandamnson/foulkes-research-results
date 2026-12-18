"""Adjacent pair at the simultaneous crossing. Enumerate actual monomial multisets."""
from finite import free,centered
from functools import cache
from itertools import permutations

@cache
def wt(n,c,i,j):
    # Set the leading variable equal to one, allowing the empty atom.
    if min(i,j)<0 or i+j>n*c:return 0
    if n==0:return 1
    if j>i:return wt(n,c,j,i)
    s=sum(wt(n-k,c,i-x,j-y) for k in range(1,n+1)
          for x in range(0,min(k*c,i)+1,k)
          for y in range(0,min(k*c-x,j)+1,k))
    assert s%n==0
    return s//n

def coeff(n,c,m,w):
    ans=0
    for p in permutations(range(3)):
        sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        ans+=sign*wt(n,c,m-1+p[1],w-2+p[2])
    return ans

if __name__=='__main__':
    for a in (25,27,29):
        b=a+1
        S=coeff(a,b,b,b)
        T=coeff(b,a,b,b)
        gain=centered(b,(b,b))-centered(a,(b,b))
        Z=centered(a,(b,))
        assert S==centered(a,(b,b)) and T-S>=gain-Z
        V=[free(a-2,3,r,s,()) for r in range(5,b-6+1) for s in range(r-4)]
        assert gain>=sum(V) and (sum(V)>Z)==(a>=27)
        print('a,b,S,T,D,Z,positive copies of different shapes,max,sum,sum-Z')
        print(a,b,S,T,gain,Z,sum(int(x>0) for x in V),max(V),sum(V),sum(V)-Z,flush=True)
