"""Boundary characters from complementary minors at -1 and -2."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
import sys
sys.path.insert(0, "../root-contraction")
from cluster import G, wedge


def weights(p):
    return [(len(p)-1-2*i,t) for i,t in enumerate(p) if t]


@cache
def pieces(d,cap):
    # Contribution from all but r=0,1. Keys are (cost,x1,x2,x3,x4,binary).
    items=[]
    for r in range(2,d+1):
        for I in combinations(range(4),r):
            for b in range(r-d,d-r+1,2):
                items.append((r-1,I,b,r%2,1))
    for i in range(4):
        for b in (-1,1):
            items.append((1,(i,),b,True,-1))
    p={(0,0,0,0,0,0):1}
    for amt,I,b,sym,sign in items:
        q=Counter(p)
        for (c,*rest),x in p.items():
            for k in range(1,min((cap-c)//amt,cap if sym else 1)+1):
                a=rest.copy()
                for i in I:a[i]+=k
                a[4]+=k*b
                q[(c+k*amt,*a)]+=sign**k*x
        p={k:v for k,v in q.items() if v}
    return p


@cache
def reduced(d,k,j):
    r=3*j-3-2*k
    ans=Counter()
    for (cost,*e),x in pieces(d,k+5).items():
        l=cost-r
        if not 0<=l<=d+1:continue
        if e[3]>j or e[2]>j+1:continue
        for h,y in weights(wedge(d,l)):
            ans[(*e[:4],e[4]+h)]+=x*y
    out=Counter()
    for seq in permutations(range(4)):
        sign=(-1)**sum(x>y for x,y in combinations(seq,2))
        for (i0,i1,i2,i3,z),a in ans.items():
            t1=j+seq[0]-i0
            t2=j+seq[1]-1-i1
            g=G(d-1,j+seq[2]-2-i2)
            h=G(d-1,j+seq[3]-3-i3)
            for u,b in weights(g):
                for v,c in weights(h):
                    out[t1,t2,z+u+v]+=sign*a*b*c
    return Counter({i:v for i,v in out.items() if v})


@cache
def profile(k):
    # H at the site just after the late term.
    ans=Counter()
    for j in range(k+2):
        for (a,b,c),x in reduced(4,k,j).items():
            ans[4,a,b,c]+=(-1)**(k+1-j)*x
    for (a,b,c),x in reduced(3,k,k+1).items():
        ans[3,a,b,c]-=x
    return Counter({i:v for i,v in ans.items() if v})


def direct(k,w,v):
    ans=Counter()
    R=2*w+v+4+3*k
    for (d,a,b,c),x in profile(k).items():
        for i,y in weights(G(d-1,w+v+a)):
            for j,z in weights(G(d-1,w+b)):
                if d==4:ans[c+i+j]+=x*y*z
                else:
                    for h in range(-R,R+1,2):
                        ans[c+i+j+h]+=x*y*z
    return ans


@cache
def expansions(d,a,b,k):
    # numerator scaled by [1]^3[2]^2[3]^2, where [j] here means z^j-z^-j
    p=Counter({(0,0,0):1})
    for i,j,h in [(1,1,a+t) for t in range(1,d)]+[(1,0,b+t) for t in range(1,d)]+(
        [(2,1,5+3*k),(0,0,3),(0,0,3)] if d==3 else [(0,0,1)]):
        q=Counter()
        for (u,v,w),n in p.items():
            q[u+i,v+j,w+h]+=n
            q[u-i,v-j,w-h]-=n
        p=q
    return p


@cache
def terms(k,short=False):
    ans=Counter()
    for (d,a,b,c),x in profile(k).items():
        assert a+1-k>=1-d
        if short and b+1-k<0:continue
        if not short:assert b+2-k>=1-d
        for (i,j,t),y in expansions(d,a,b,k).items():
            assert not (i%2 or (j-1)%2 or (t+c-13)%2)
            ans[i//2,(j-1)//2,(t+c-13)//2]+=x*y
    return {t:x for t,x in ans.items() if x}


if __name__=="__main__":
    # Independently use the occupied alphabet with positive transverse degrees.
    sys.path.insert(0,"../neighboring-tails")
    from neighbors import top
    for k in (0,1):
        for w,v in ((0,0),(0,3),(1,0),(1,1),(1,4),(2,0),(2,3)):
            u=w+1+2*k
            if u<2:continue
            m=w+u+v
            mu=(m,m,u+v,u)
            H=direct(k,w,v)
            assert H==top(mu,k+3)[1]
            print("k,w,v",(k,w,v),"dimension",sum(H.values()),
                  "multiplicity",H[v]-H[v+2])
