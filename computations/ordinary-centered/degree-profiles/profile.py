"""Certified lower bound for profiles with a highest block of three sites."""
def partitions(N):
    p=[1]
    for m in range(1,N+1):
        total=0
        i=1
        while i*(3*i-1)//2 <=m:
            for j in (i*(3*i-1)//2,i*(3*i+1)//2):
                if j<=m:
                    total+=(-1)**(i+1)*p[m-j]
            i+=1
        p.append(total)
    return p


def lower(N,max_t):
    # F before iteration t is the finite product with j=3,...,t-1
    F=[1]+[0]*N
    low=[0]*(N+1)
    for t in range(4,min(max_t,(N-4)//3)+1):
        j=t-1
        # Truncate m_j at 12. The polynomial sum (2m+1)x^(mj), 0<=m<=12,
        # has numerator 1+y-27y^13+25y^14 over (1-y)^2 for y=x^j.
        for r in range(N,j-1,-1):
            F[r]+=F[r-j]
            if r>=13*j: F[r]-=27*F[r-13*j]
            if r>=14*j: F[r]+=25*F[r-14*j]
        for _ in range(2):
            for r in range(j,N+1):
                F[r]+=F[r-j]
        if t<7: continue
        tot=0
        for r in range(N-3*t-3):
            tot+=F[r]
            h=2*(r//3)+1
            low[r+3*t+4]+=(tot+h-1)//h
    return low


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    N=8749
    p=partitions(N)
    low=lower(N,170)
    last=max(i for i in range(1,N+1) if low[i]<p[i-1])
    assert last==166
    print('last failed comparison for the coarse bound',last)
    for i in sorted(set([last,last+1,50,100,200,500,1000,N])):
        print(i,low[i],p[i-1])

