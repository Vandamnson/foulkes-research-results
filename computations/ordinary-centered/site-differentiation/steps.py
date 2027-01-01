"""Exact highest multiplicities for the comparison by differentiation."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'marked-restriction'))
from boundary import centered,pleth

assert __debug__

def mult(n,c,tail):
    a=n*c-sum(tail)
    if a<tail[0]:
        return 0
    return pleth(n,c,(a,)+tail,0)

def site(n,c,tail):
    return mult(n,c,tail)-mult(n-1,c,tail)

def run(a,b):
    counts=Counter()
    for x in range(a-2):
        for q in range(2,min(a-1-x,(b-x)//2)+1):
            u=x+q
            for h in range(1,a-1):
                for sub in combinations_with_replacement(range(1,q+1),h-1):
                    nu=(q,)+sub[::-1]
                    B=b+x
                    tail=(B,)+nu
                    p=sum(nu)
                    C=[centered(s,x,nu) for s in range(a)]
                    W=site(b,a,tail)
                    J=mult(a,b,tail)-mult(a,b-1,tail)
                    assert W>=C[a-1]==J
                    if u==2:
                        s=2 if h>=2 else 3
                    else:
                        s=u-1 if C[u-1]==0 else u
                    c=s+1
                    assert s+1<=a
                    if C[s]:
                        assert q<=b-s and c-1>=u and 2*(x+s)+p<=(s-1)*c+1
                        assert (b-1)*c+1>=2*B+p
                        assert site(b,c,tail)>=C[s]
                        counts['differential']+=1
                        counts['tight differential']+=int(2*(x+s)+p==(s-1)*c+1)
                        counts['tight padding']+=int(q==b-s)
                    for r in range(s+1,a):
                        if h>=r:
                            assert C[r]==0
                            continue
                        assert max(u,3)<=r
                        assert b*r+1>=2*B+p
                        assert (b-1)*r+2>=B+p+q
                        # The displayed marker inequality concerns actual K.
                        # For these labels the lift condition holds at r+1.
                        # At cap r use the cohomology correction of the
                        # marked-restriction draft, Section 5.
                        assert (b-1)*(r+1)+1>=2*B+p
                        actual=site(b,r,tail)
                        reflected=(B-1,b*r-B-p-r+1)+nu
                        if reflected[0]>=reflected[1]>=q:
                            k=pleth(b-1,r,reflected,0)
                            actual+=k
                            counts['H1 corrections']+=int(k>0)
                        assert site(b,r+1,tail)-actual>=C[r]-C[r-1]>=0
                        counts['marker']+=1
                        counts['nonzero marker']+=int(C[r]>C[r-1])
                    counts['labels']+=1
                    counts['equal']+=int(W==J)
                    counts['source sum']+=J
                    counts['target sum']+=W
    print(a,b,dict(counts),flush=True)

if __name__=='__main__':
    for a in range(4,8):
        for b in (a+1,a+2):
            run(a,b)
