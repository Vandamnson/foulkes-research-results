"""Expand the pair determinants with two Z rows and one earlier A position."""
from collections import defaultdict
from math import comb


def multiply(P,Q):
    out=defaultdict(int)
    for a,x in P.items():
        for b,y in Q.items():
            key=tuple(i+j for i,j in zip(a,b))
            out[key]+=x*y
    return {a:x for a,x in out.items() if x}


def plus(*args):
    out=defaultdict(int)
    for k,P in args:
        for a,x in P.items():out[a]+=k*x
    return dict(out)


# Set earlier Z entries to zero, earlier A to one.
Ai,Aj,Xi,Yi,Xj,Yj=[{tuple(int(i==j) for j in range(6)):1} for i in range(6)]
minor=plus((1,multiply(Xi,Yj)),(-1,multiply(Xj,Yi)))


def test(c,e,t,s,special=False):
    # Row form (1,s). Slots have A degrees (2,3).
    a=plus((1,Xi),(s,Yi))
    b=plus((1,Xj),(s,Yj))
    pair=plus((1,multiply(Ai,b)),(-1,multiply(Aj,a)))
    if t==0:
        blocks=[pair]*(c+2)+[b]*(e-2)+[Aj]*(3-c)
        used=e-2
    elif special:
        blocks=[minor,pair,pair,Ai,Aj,Aj]
        used=1
    else:
        # Consume t earlier A for the tall determinants, c-t for i,
        # e-3 for j. Use 3-t of the two A slots at i for j.
        blocks=[minor]*t+[a]*(c-t)+[b]*(e-3)+[pair]*(3-t)+[Ai]*(t-1)+[Aj]*3
        used=t+(c-t)+(e-3)
    assert used<= (1 if special else c+e-3)
    P={(0,)*6:1}
    for block in blocks:P=multiply(P,block)
    result={(x,y):v for (i,j,w,x,z,y),v in P.items() if (i,j)==(2,3)}
    assert all(w+x==c and z+y==e for i,j,w,x,z,y in P if (i,j)==(2,3))
    return [result.get((x,y),0) for x in range(c+1) for y in range(e+1)]


def rank(rows):
    prime=1000000007
    pivots={}
    for row in rows:
        for k,v in enumerate(row):
            v%=prime
            if not v:continue
            if k in pivots:
                for j in range(k,len(row)):row[j]=(row[j]-v*pivots[k][j])%prime
            else:
                q=pow(v,-1,prime)
                pivots[k]=[q*u%prime for u in row]
                break
    return len(pivots)


def check(c,e,special=False):
    rows=[]
    for t in range(2 if special else c+1):
        for s in range(1+c+e-2*t):
            row=test(c,e,t,s,special)
            if s==0:
                value=(-1)**c*comb(c+2,c) if t==0 else (-2 if special else 1)
                assert row[t]==value
            rows.append(row)
    actual=rank(rows)
    assert actual==(c+1)*(e+1)-int(special)
    return actual


if __name__=='__main__':
    print('degrees (2,2), types (4) and (3,1), rank',check(2,2,True),'of 9')
    for c in (1,2):
        print('degree',c,'against 3 to 18, ranks',[check(c,e) for e in range(3,19)])
    # Binary exceptional derivative. The separating bracket polynomial on
    # i,k,j is [i,k]^2 [j,i]^3 A_j^2. Additional doubles each contribute
    # [j,l]^2. For the old input l,k are pure A, i uses one more Z.
    ik=plus((1,multiply(Ai,Xj)),(-1,multiply(Aj,Xi)))
    # Earlier position j now has A=Z=1, with column degrees retained at i,k.
    ji=plus((1,Xi),(-1,Ai))
    F={(0,)*6:1}
    for factor in [ik]*2+[ji]*3:F=multiply(F,factor)
    old=F.get((2,2,3,0,0,0),0)
    new=F.get((5,2,0,0,0,0),0)
    assert old==3 and new==0
    print('separating coefficients on old and new inputs',old,new)
