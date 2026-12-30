"""Independent marked triangle identity with all leaf counts at s=3."""
from math import comb, prod
from collections import defaultdict


def graph(t,leaves):
    n=t+1
    row=defaultdict(int)
    edges=[(1,2)]*3+[(v,h) for h,v in enumerate(leaves,4)]
    for r in range(n):
        terms=defaultdict(int)
        for i,c in [(1,1),(0,-1)]:
            if i!=r:
                terms[(0,)*n,tuple(int(j==i) for j in range(n))]+=c
        for i,j in edges:
            out=defaultdict(int)
            for h,k in [(i,j),(j,0),(0,i)]:
                if r in (h,k):
                    continue
                for (e,d),w in terms.items():
                    if not w:
                        continue
                    degrees=tuple(u+(v in (h,k)) for v,u in enumerate(d))
                    for a,sign in [(h,1),(k,-1)]:
                        exps=e[:a]+(e[a]+1,)+e[a+1:]
                        out[exps,degrees]+=sign*w
            # A leaf never occurs again. A missing nondeleted leaf has
            # Euler factor zero, and a lone scalar exponent pairs to zero.
            if j>=4:
                terms={key:v for key,v in out.items()
                       if not key[0][j] and (j==r or key[1][j]) and v}
            else:
                terms=out
        for (e,d),w in terms.items():
            if 1 not in e:
                row[tuple(sorted(x for x in e if x))]+=w*prod(d[:r]+d[r+1:])*prod(1-j for j in e)
    return {k:v for k,v in row.items() if v}


def formal(t,ix):
    # Evaluate the divided coefficient at ix of
    # T(X,Y)+T(W,Y)-T(X,W)-T(W,X) with W=-X-Y-Z.
    row=defaultdict(int)
    d=t-3
    for i in range(d+1):
        for j in range(d-i+1):
            k=d-i-j
            factor=(4+i)*(3+j)*k
            def put(a,b,c):
                if a>ix[0] or b>ix[1] or c>ix[2]:
                    return 0
                return (-1)**(d-a-b-c)*prod(comb(x,y) for x,y in zip(ix,(a,b,c)))
            v=int((i,j,k)==ix)+put(0,j,k)-put(i,0,k)-put(j,0,k)
            for r in range(4):
                e=(i+3-r,j+r,k)
                if 1 not in e:
                    row[tuple(sorted(x for x in e if x))]+=v*factor*comb(3,r)*(-1)**r*prod(1-x for x in e)
    return {k:v for k,v in row.items() if v}


if __name__=='__main__':
    for t in (5,7,9):
        count=nonzero=0
        for i in range(t-2):
            for j in range(t-2-i):
                k=t-3-i-j
                row=graph(t,[1]*i+[2]*j+[3]*k)
                assert row==formal(t,(i,j,k)), (i,j,k,row,formal(t,(i,j,k)))
                count+=1
                nonzero+=int(bool(row))
        print('t =',t,'rows =',count,'nonzero =',nonzero,flush=True)
