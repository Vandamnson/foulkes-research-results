"""Check weights of the source product, centered factor and the explicit tableau."""
assert __debug__


def inspect(N):
    L,a,b = 12*N,14*N+1,14*N+2
    nu = [2*N+1]+[x for x in range(2*N,3,-2) for _ in range(2)]+[2]*(10*N-1)
    assert len(nu)==L-2 and sum(nu)==2*N*N+24*N-5
    assert 2*b<=L*(L-2*nu[0])
    drops = [(i,x-y) for i,(x,y) in enumerate(zip(nu,nu[1:]),1) if x!=y]
    assert drops==[(1,1)]+[(2*i-1,2) for i in range(2,N+1)]
    A = a*b-b-sum(nu)
    assert A>=b
    # Start with J and add the n filled squares and the final first letter.
    weight = [3*(a-3)+4,4,1]+[0]*(L-3)
    coeff = 6*N-1
    weight[0] += coeff*(2*a-2)+a
    weight[1] += 2*coeff
    for j in range(1,N+1):
        h = 2+sum(t>=2*j for t in nu)
        weight[0] += 2*(a-h)
        for l in range(h):
            weight[l] += 2
    assert weight==[A,b]+nu
    rho = [2*N,2*N]+nu[1:]
    assert len(rho)==L-1 and min(rho)>=2 and all(x%2==0 for x in rho)
    exp = [(x-y)//2 for x,y in zip(rho,rho[1:]+[0])]
    assert min(exp)>=0 and sum((i+1)*2*c for i,c in enumerate(exp))==sum(rho)
    # Leading principal minors on the first L-1 rows of e_i-e_L.
    # Their Gram matrix is identity plus the all-ones matrix.
    gram = 1
    for i,x in enumerate(exp,1):
        gram *= (i+1)**x
    assert gram>0
    k = 5*N+1
    tab = [1]*k+[2]*(a-L)+[3]+[1]*(a-1-k)
    counts = [0,0,0]
    for row in tab:
        counts[row-1] += 1
        assert counts[0]>=counts[1]>=counts[2]
    assert counts==[a-1,a-L,1]
    maj = sum(i for i,(x,y) in enumerate(zip(tab,tab[1:]),1) if x<y)
    assert maj==b-(2*N-1)
    return L,a,b,A,len(drops),maj


def main():
    print("N L a b A drops major_index")
    for N in range(2,129):
        result = inspect(N)
        if N in (2,3,10,64,128):
            print(N,*result)
    print("family members checked",127)


if __name__=="__main__":
    main()
