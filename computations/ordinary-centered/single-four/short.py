"""Small site offsets for a single four via complementary minors."""
import sys
from functools import cache
from collections import Counter
from itertools import permutations, combinations
sys.path.insert(0,"../rank-compensation")
from edge import weights,G,wedge,late,singles,direct,genuine,scalar,coef

def pieces(d,cap,limits):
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
                if any(i and a[i]>limits[i-1] for i in I):break
                a[4]+=k*b
                q[(c+k*amt,*a)]+=sign**k*x
        p={k:v for k,v in q.items() if v}
    return p


@cache
def boundary(d,u,w,f,j):
    # T_d(L+j), leaving G(d-1,v+B) unexpanded.
    alpha=(w+f+j,w+f+j,f+j,j)
    cost=w+2*f-u-2+3*j
    cap=cost+d+1
    if cap<0:return {}
    limits=(alpha[1]+2,alpha[2]+1,alpha[3])
    poly=Counter()
    for (c,x,y,z,t,e),a in pieces(d,cap,limits).items():
        l=c-cost
        if not 0<=l<=d+1 or y>alpha[1]+2 or z>alpha[2]+1 or t>alpha[3]:continue
        for perm in permutations(range(4)):
            b=alpha[1]-1+perm[1]-y
            h=alpha[2]-2+perm[2]-z
            i=alpha[3]-3+perm[3]-t
            if min(b,h,i)<0:continue
            sign=(-1)**sum(r>s for r,s in combinations(perm,2))
            for r,n in singles(d,b,h,i,l).items():
                poly[alpha[0]+perm[0]-x,e+r]+=sign*a*n
    return {i:x for i,x in poly.items() if x}

@cache
def profile(u,w,f,k):
    # Each entry (e,factors) represents z^e times a product of G(i,v+a).
    H=Counter()
    shift=u+w+f+k+2
    for j in range(k+1):
        for (b,e),x in boundary(4,u,w,f,j).items():
            H[e,((3,b),)]+=(-1)**(k-j)*x
    for (b,e),x in boundary(3,u,w,f,k).items():
        H[e,((2,b),(1,shift))]-=x
    if late(u,w,f,k):
        H[0,((2,shift-1),(1,0))]+=1
    return {i:x for i,x in H.items() if x}


def expanded(u,v,w,f,k):
    h=Counter()
    for (e,factors),x in profile(u,w,f,k).items():
        a=Counter({e:x})
        for i,b in factors:
            q=Counter()
            for z,c in weights(G(i,v+b)):
                for j,n in a.items():q[z+j]+=n*c
            a=q
        h.update(a)
    return h

def character(v,f,k):
    h=expanded(1,v,0,f,k)
    if k:
        for i in range(-v-2,v+3,2):
            for j in range(f-2*v-2,2*v+3-f,2):
                h[i+j]+=(-1)**k
    return Counter({k:v for k,v in h.items() if v})

def terms(f,k):
    p=Counter()
    for (e,factors),x in profile(1,0,f,k).items():
        p[e,tuple((a,1,b) for a,b in factors)]+=x
    if k:
        p[0,((1,1,2),(1,2,2-f))]+=(-1)**k
    out=Counter()
    for (e,factors),x in p.items():
        i=sum(a*b for a,b,c in factors)
        t=e+sum(a*c for a,b,c in factors)
        assert i==3
        q=Counter({(i,t-2):x,(i,t+2):x})
        den=[1,1,2,3]
        for a,b,c in factors:
            assert 60*b+c>=0
            for j in range(1,a+1):
                den.remove(j)
                q.subtract({(d-2*b,h-2*(c+j)):v for (d,h),v in q.items()})
        for j in den:
            q.subtract({(d,h-2*j):v for (d,h),v in q.items()})
        out.update(q)
    return {t:x for t,x in out.items() if x}

def test(f,k):
    p=[1]+[0]*500
    for j in range(1,4):
        for i in range(j,len(p)):p[i]+=p[i-j]
    for v in range(max(k-1,0),60):
        h=character(v,f,k)
        assert genuine(h)
        if k and v<=4:assert h==direct(1,v,0,f,k)
        assert 2*h[2]-h[0]-h[4]>=0 or (v,f,k)==(0,2,0)
    q=terms(f,k)
    def value(v):
        ans=0
        for (d,t),x in q.items():
            assert (v*d+t)%2==0
            if v*d+t>=0:ans+=x*p[(v*d+t)//2]
        return ans
    for v in range(60+f%2,72,2):
        for d,t in q:
            assert (d>0 and v*d+t>=0) or (d<0 and v*d+t<0)
        seq=[value(v+12*j) for j in range(4)]
        h=character(v,f,k)
        assert seq[0]==2*h[2]-h[0]-h[4]
        while seq:
            assert seq[0]>=0 and (len(seq)>1 or seq[0]==0),(v,f,k,seq)
            seq=[a-b for b,a in zip(seq,seq[1:])]
    print("f,k",f,k,"summands",len(profile(1,0,f,k)),"numerator",len(q),
          "progressions",6)

if __name__=="__main__":
    for f in (1,2):
        for k in (0,1,2):
            test(f,k)
