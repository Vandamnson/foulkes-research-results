"""Check partial fractions and invariance under individual crossing reversals."""
from collections import Counter
from columns import grid, data, small, sites, reference
assert __debug__


def pieces(lam,n,c,r,sign):
    k,p,h=data(n,lam,r,sign)
    M,Q=lam[1]-r,lam[2]-r
    for tau in (-1,0,1):
        # Variables numbered -1,0,1 stand for 1,x,u. Cancel two factors
        # from Delta, retaining the Laurent monomial from reversed factors.
        left,right=[j for j in (-1,0,1) if j!=tau]
        shift=[0,0,0]
        s=1
        for j in (left,right):
            if (tau-j)*sign<0:
                shift[tau]-=sign
                shift[j]+=sign
                s=-s
        result=[0,0]
        for (a,b,t,g,h0),v in small(p,h,sign,"full"):
            for flip in (0,1):
                w=[M+a-shift[0],Q+b-shift[1],0]
                w[left]+=flip
                w[right]-=flip
                for j in range(n+1):
                    # Inverse powers at infinity have the opposite coefficient.
                    power=k+t-j
                    q=w.copy()
                    q[tau]+=sign*power
                    if min(q[:2])<0:
                        continue
                    term=sites(n,j,c-r,sign,*q[:2],g,h0)
                    result[int(power<0)]+=s*v*(-1)**((power+flip+int(power<0))%2)*term
        yield tau,*result


def main():
    tally=Counter()
    for n,c,r in ((4,5,1),(5,5,1),(5,6,3),(6,6,3)):
        for lam,sign in grid(n,c,r,4):
            vals=list(pieces(lam,n,c,r,sign))
            assert sum(a for _,a,_ in vals)==reference(lam,n,c)
            for tau,a,b in vals:
                assert a==b,(n,c,r,lam,sign,tau,a,b)
                tally[sign,tau,'matched']+=1
                tally[sign,tau,'nonzero']+=int(a!=0)
        sites.cache_clear()
    print("direction pole exact matches nonzero partial contributions")
    for sign in (-1,1):
        for i,name in enumerate(("one","x","u"),-1):
            print(sign,name,tally[sign,i,'matched'],tally[sign,i,'nonzero'])
    print('total individual reversals',sum(v for k,v in tally.items() if k[-1]=='matched'))
    assert all(tally[e,i,'matched'] for e in (-1,1) for i in (-1,0,1))
    assert sum(v for k,v in tally.items() if k[-1]=='nonzero')>0


if __name__=="__main__":
    main()
