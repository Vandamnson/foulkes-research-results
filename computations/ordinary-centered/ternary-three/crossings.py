"""Reverse the three simple fractions on each side independently."""
from double import data, sites, grid, initial, expand, reference
assert __debug__


def pieces(lam,n,c,r,sign):
    axis=2 if sign==1 else 3
    f=initial(n,lam,r)
    expand(f,5-axis)
    for tau in (-1,0,1):
        left,right=[j for j in (-1,0,1) if j!=tau]
        shift=[0,0,0]
        s=1
        for j in (left,right):
            if (tau-j)*sign<0:
                shift[tau]-=sign
                shift[j]+=sign
                s=-s
        result=[0,0]
        for key,v in f.items():
            if not v or key[5-axis]<0:
                continue
            M,Q,h,j,g,l=key
            for flip in (0,1):
                w=[M-shift[0],Q-shift[1],0]
                w[left]+=flip
                w[right]-=flip
                for a in range(n+1):
                    power=key[axis]-a
                    z=w.copy()
                    z[tau]+=sign*power
                    if min(z[:2])<0:
                        continue
                    H,J=(a,j) if sign==1 else (h,a)
                    term=sites(n,c-r,H,J,*z[:2],g,l,"full")
                    result[int(power<0)]+=s*v*(-1)**((power+flip+int(power<0))%2)*term
        yield tau,*result


def main():
    count=nonzero=0
    for n,c,r in ((5,5,2),(5,6,2),(6,5,2),(5,6,4)):
        for sign in (1,-1):
            old=count
            for lam in grid(n,c,r,3):
                terms=list(pieces(lam,n,c,r,sign))
                assert sum(a for _,a,_ in terms)==reference(lam,n,c)
                for t,a,b in terms:
                    assert a==b,(n,c,r,lam,sign,t,a,b)
                    count+=1
                    nonzero+=a!=0
            print("n c even sign",n,c,r,sign,"matches",count-old)
        sites.cache_clear()
    print("partial fractions",count,"nonzero",nonzero)
    assert nonzero>0


if __name__=="__main__":
    main()
