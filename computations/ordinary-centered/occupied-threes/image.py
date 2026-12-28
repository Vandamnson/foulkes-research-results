"""Coefficient tests for the image of the connecting map at n=2r."""
import sys
sys.path.insert(0,"../three-rectangle")
from endpoints import prefix,check,G

def rows(r):
    # n, s, h for the 3 products after restriction.
    return ((r-3,r,3),(r-2,r-1,3),(r-1,r-2,3))
def anchor(n,u,s,h,L=350):
    i=u+s
    W=n+i+h
    assert h==3 and W>=6
    for tail in (False,True):
        alpha=n*i+(-W if tail else W-1)
        assert 12*(W*L+alpha)<=16*W*(L-u)
        I=prefix(W)
        J=I if tail else (1,)+prefix(W-1)
        terms=[(1,0,0,I,J,G(n,i))]
        I=tuple([s+j for j in prefix(n)]+[n+s+h+j for j in prefix(u)])
        J=tuple(sorted(prefix(n)+prefix(u)))
        gamma=s+h
        if tail:
            if n+u==1:assert 2*gamma>W and 2*gamma*(L-u)>W*L+n*i-W
            else:terms.append((-1,gamma,-gamma*u,I,J,(1,)))
        else:
            terms.append((-1,0,0,I,(1,)+J,(1,)))
            terms.append((1,gamma,W-gamma*u,I,(1,)+J,(1,)))
        ans=check(W,alpha,terms,L)
        if ans is not True:return tail,ans
    return True

if __name__=="__main__":
    failures=total=0
    for r in range(3,18):
        for n,s,h in rows(r):
            for u in range(1,16-n):
                total+=1
                ok=anchor(n,u,s,h)
                if ok is not True:
                    failures+=1
                    print("failed",n,u,s,h,ok)
        print("through",r,"products",total,"failures",failures)
    assert not failures
