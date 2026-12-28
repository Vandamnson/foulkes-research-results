"""Check successive exterior differences through N=400 with unbounded integers."""
from math import comb
assert __debug__

def data(N):
    # Iterate in j over the widths of exterior powers of U_{N-2}.
    H=N//2
    old=[1]
    for j in range(1,H):
        c=j*(N-1-j)//2+1
        t=len(old)-1
        now=old+old[-2::-1]
        u=N-j
        if len(now)<c:now+=[0]*(c-len(now))
        else:del now[c:]
        for r in range(c-1,u-1,-1):now[r]-=now[r-u]
        for r in range(j,c):now[r]+=now[r-j]
        shift=H-j
        f=now.copy()
        for k in range(shift,c):
            a=k-shift
            f[k]-=old[a if a<=t else 2*t-a] if a<=2*t else 0
        loss=[(2*(c-1-r),f[r]-f[r-1]) for r in range(1,c) if f[r]<f[r-1]]
        assert 2*sum(now)-now[-1]==comb(N-1,j)
        yield j,loss,c,f
        old=now

def main():
    count=coeff=total=table=0
    print("Table for h<=22. Columns h, j, list of (weight, negative multiplicity).")
    for h in range(2,201):
        for j,t,c,f in data(2*h):
            count+=1
            coeff+=c
            total+=len(t)
            if h<=22:
                if t:
                    print(h,j,t)
                    table+=len(t)
                continue
            def mu(w):
                r=c-1-w//2
                assert not w%2 and 0<=r<c
                return f[r]-(f[r-1] if r else 0)
            expect=[]
            if j==1:expect=[(0,-1)]
            elif j==2 and h%2:expect=[(2*h-2,-1)]
            elif j in (3,4) and (h-j)%2:
                expect=[(2,-1)]
                assert min(mu(w) for w in (0,4,2*(h-j)-2,2*(h-j),2*(h-j)+2))>=1
            elif j==h-1:
                expect=[(2*c-4,-1)]
                assert mu(2*c-6)>=1
            assert t==expect,(h,j,t,expect)
    print("pairs",count,"coefficients",coeff,"all losses",total,"small table losses",table)


if __name__=="__main__":main()
