"""Compare finite alphabets from tableaux with the cycle-index calculation."""
from spaces import *

@cache
def tableaux(shape):
    if not shape:return ((),)
    return tuple(w+(i,) for i,v in enumerate(shape) if v>(shape[i+1] if i+1<len(shape) else 0)
                 for w in tableaux(tuple(x-int(j==i) for j,x in enumerate(shape) if x>int(j==i))))

@cache
def tableau_poly(shape,H,K):
    d=len(shape) and sum(shape) or 0
    out=Counter()
    for rows in tableaux(shape):
        steps=[d-i for i in range(1,d) if rows[i]>rows[i-1]]
        h=len(steps)
        b=sum(steps)
        assert b>=h*(h+1)//2
        if h<=H:
            for j,v in enumerate(G(H-h,d)):
                if j+b>K:break
                out[j+b]+=v
    return tuple(out[i] for i in range(K+1))

def run():
    K=18
    stats=Counter()
    for p in range(9):
        for nu in parts(p,8):
            for d in range(len(nu),p+1):
                m={}
                for sig in parts(d,d):
                    z=sum(size*occupied(cyc,nu)*chi(sig,cyc) for cyc,size in cycledata(d))
                    assert z>=0 and z%factorial(d)==0
                    if z:
                        stats['nonzero Specht multiplicities']+=1
                        m[sig]=z//factorial(d)
                for H in (0,1,2,3,6,K):
                    v=site_count(nu,d,H,K)
                    a=[0]*(K+1)
                    for sig,num in m.items():
                        for j,x in enumerate(tableau_poly(sig,H,K)):a[j]+=num*x
                    assert tuple(a)==v
                    stats['scalar coefficients']+=len(a)
                    stats['positive coefficients']+=sum(x>0 for x in a)
    print('Tableau and cycle-index tests',dict(sorted(stats.items())))

def large():
    # Check scalar growth and truncation at moderate scales, without using asymptotic constants.
    # Compute at every v <= m, comparing the actual pair counts at v-s and v.
    num=0
    best=(0,1)
    def table(k,cutoff,n):
        a=[1]+[0]*n
        for j in range(1,k+1):
            for i in range(j,n+1):a[i]+=a[i-j]
            for i in range(n,j+cutoff-1,-1):a[i]-=a[i-j-cutoff]
        return a
    for N,m,H in ((180,400,100),(300,660,132),(430,980,178)):
        for d in (0,1,18,50,N//2,N-2,N):
            for h in (0,5,10,20):
                if h>d or h*(h+1)//2>m:continue
                full=[1]+[0]*m
                for k in (d,N-d):
                    for j in range(1,k+1):
                        for i in range(j,m+1):full[i]+=full[i-j]
                a=table(d,H-h,m)
                b=table(N-d,H,m)
                for v in range(H,m+1,5):
                    trunc=sum(a[i]*b[v-i] for i in range(v+1))
                    shift=full[v-H]
                    assert shift<trunc<=full[v]
                    if best[0]*trunc<best[1]*shift:best=shift,trunc
                    num+=1
    print('Partition growth tests',num,'largest ratio (numerator, denominator)',best)

if __name__=='__main__':
    run()
    large()

