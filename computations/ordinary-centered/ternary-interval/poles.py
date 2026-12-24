"""Expand one column at a time on opposite sides of each simple pole."""
from interval import initial, factors, sites, reference
assert __debug__


def pieces(lam,n,degree,c,m,axis):
    A,B,q,*rows=lam+(0,)*(n-len(lam))
    h=tuple(sum(v>=c+j for v in rows) for j in range(1,m+1))
    p=tuple(v-c-m for v in rows if v>c+m)
    r=tuple(c-v for v in reversed(rows) if v<c)
    Y=range(2,2+m)
    f=initial(h,p,r,"all").copy()
    for i in Y:
        if i!=axis:
            for j in (-1,0,1):
                factors(f,i,j,1,True)
    # Number -1 denotes 1 in the three leading letters.
    for tau in (-1,0,1):
        left,right=[j for j in (-1,0,1) if j!=tau]
        shift=[0,0,0]
        sign=1
        for j in (left,right):
            if tau<j:
                shift[tau]-=1
                shift[j]+=1
                sign=-sign
        result=[0,0]
        for key,v in f.items():
            if not v or any(key[i]<0 for i in Y if i!=axis):
                continue
            P=key[Y.stop:Y.stop+len(p)]
            R=key[Y.stop+len(p):]
            for flip in (0,1):
                rem=[B-c+key[0]-shift[0],q-c+key[1]-shift[1],0]
                rem[left]+=flip
                rem[right]-=flip
                for t in range(n+1):
                    power=key[axis]-t
                    w=rem.copy()
                    w[tau]+=power
                    if min(w[:2])<0:
                        continue
                    counts=tuple(sorted((t if i==axis else key[i] for i in Y),reverse=True))
                    value=sites(n,degree-c,c%2,counts,*w[:2],P,R)
                    outside=int(power<0)
                    result[outside]+=sign*v*(-1)**((power+flip+outside)%2)*value
        yield result


def main():
    total=nonzero=0
    for n,degree in ((4,6),(5,5),(5,6)):
        prior=total
        for c,m in ((0,2),(0,3),(1,2),(1,3),(2,2)):
            for rows in ((3,),(4,),(3,1),(4,1),(4,2)):
                if len(rows)>n-3 or rows[0]<c+m:
                    continue
                q=rows[0]
                B=q+1
                A=n*degree-B-q-sum(rows)
                if A<B:
                    continue
                lam=(A,B,q)+rows
                for axis in range(2,2+m):
                    values=list(pieces(lam,n,degree,c,m,axis))
                    assert sum(x for x,y in values)==reference(lam,n,degree)
                    for x,y in values:
                        assert x==y,(lam,c,m,axis,x,y)
                        total+=1
                        nonzero+=x!=0
        sites.cache_clear()
        print("n degree",n,degree,"crossings",total-prior)
    print("individual crossings",total,"nonzero parts",nonzero)
    assert nonzero>0


if __name__=="__main__":
    main()
