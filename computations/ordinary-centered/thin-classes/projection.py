"""Compress a noncommuting change of law along two nested restriction steps."""
from collections import Counter, defaultdict
from math import exp, log
from branching import dim, laws
from transfers import trace


def compressed(K,j,omit,B,L):
    # Trace on the GL_j hook summand. On this weight its projection is
    # the sum-zero projector on the nonempty coordinates of the prefix.
    k=sum(x>0 for x in K[:j])
    if k<2:
        return 0.0
    totals=Counter(K[omit:])
    factor=1.
    ans=k-1
    for x,g in totals.items():
        b=B+2*x
        l=min(g,L)
        for i in range(l):
            factor*=1+i/b
        if x and g>1:
            ratio=exp((l-1)/(g-1)*log((b-1)/(b+l-1)))
            r=K[omit:j].count(x)
            # Trace of the product of two sum-zero projectors.
            overlap=r-r/k-r/g+r*r/(g*k)
            ans+=(ratio-1)*overlap
    return factor*ans


def check():
    transitions=events=0
    largest=0
    B,L=73,3
    for n in range(4,8):
        for m in range(4,9):
            weights=laws((m-1,1)+(0,)*(n-2))
            for j in range(3,n):
                tabs=[defaultdict(Counter) for _ in range(2)]
                for K in weights:
                    for tab,omit in zip(tabs,(0,j)):
                        full=trace(K,range(omit),B,L)
                        assert abs(compressed(K,n,omit,B,L)-full)<1e-10
                        u=compressed(K,j,omit,B,L)
                        v=compressed(K,j-1,omit,B,L)
                        for left,right,w in ((True,True,v),(True,False,u-v),
                                             (False,False,full-u)):
                            if abs(w)<1e-10:
                                continue
                            assert w>0
                            x,y=sum(K[:j]),sum(K[:j-1])
                            parent=(x-int(left),int(left))+(0,)*(j-2)
                            child=(y-int(right),int(right))+(0,)*(j-3)
                            tab[parent][child]+=w
                            events+=1
                q,reduced=tabs
                for parent in reduced:
                    assert q[parent].keys()==reduced[parent].keys()
                    for child in reduced[parent]:
                        a=q[parent][child]/sum(q[parent].values())
                        b=reduced[parent][child]/sum(reduced[parent].values())
                        assert abs(b-float(dim(child)/dim(parent)))<1e-10
                        assert abs(log(a/b))<=8*j*L/B
                        largest=max(largest,abs(log(a/b)))
                        transitions+=1
    # On K=(2,1,1), prefix {0,1} and group {1,2} overlap in one
    # coordinate. Their two rank-one projections fail to commute.
    R=[[1,-1,0],[-1,1,0],[0,0,0]]
    S=[[0,0,0],[0,1,-1],[0,-1,1]]
    def mul(a,b):
        return [[sum(x*y for x,y in zip(u,v)) for v in zip(*b)] for u in a]
    assert mul(R,S)!=mul(S,R)
    assert largest>1e-6
    print("Noncommuting example checked, projected weights, conditional transitions",
          events,transitions)
    print("Maximum absolute log ratio vs ordinary branching %.8f"%largest)


if __name__=="__main__":
    check()
