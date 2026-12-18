"""Direct ordinary increments, all two-position tests, and the small-degree table."""
from math import comb
from increments import ordinary,weight,schur,strips

def coefficient(d,p,j,T):
    # Numerator of (5), expanding the two linear factors.
    val=0
    t=(0,1,-1)
    for i,c in enumerate((2,-1,-1)):
        x,y=[u-t[i] for h,u in enumerate(t) if h!=i]
        val+=c**d*sum(v*comb(p-2,j-r)*(T-t[i])**(j-r)
                       for r,v in enumerate((1,x+y,x*y)) if 0<=j-r<=p-2)
    return val

def triples():
    total=boundary=0
    for d in range(3,64,2):
        for p in range(d+1,d+8):
            # Every predicted nonzero leading coefficient is checked by
            # exact finite differences, without evaluating it symbolically.
            for j in range(d+1):
                total+=1
                if j<=p-2:
                    diff=sum((-1)**(j-i)*comb(j,i)*coefficient(d,p,j,i)
                             for i in range(j+1))
                    from math import factorial
                    assert diff==factorial(j)*comb(p-2,j)*(2**d-2)!=0
                else:
                    assert p==d+1 and j==d
                    assert coefficient(d,p,j,1)<0
                    boundary+=1
    for p in range(2,201):
        assert coefficient(1,p,2,0)==-2-2*(2+3*(p-2)+comb(p-2,2))
    print('triple types endpoint harmonic',total,boundary,199,flush=True)

def partitions(d,greatest,length):
    if not d:
        yield ()
    elif length:
        for v in range(1,min(greatest,d)+1):
            for u in partitions(d-v,v,length-1):yield (v,)+u

def small():
    for a in (3,4):
        tests=equal=strict=0
        for m in range(a+1,2*a+2):
            for d in range(2*a+2-m):
                for nu in partitions(d,m,a-2):
                    for b in range(a+1,m+1):
                        mu=(m,)+nu
                        lam=(a*b-sum(mu),)+mu
                        if lam[0]<m:continue
                        S=ordinary(a,b,lam)
                        T=ordinary(b,a,lam)
                        assert S<=T
                        tests+=1;equal+=S==T;strict+=S<T
        print('small tests equality strict',a,tests,equal,strict)

def last():
    for d in range(3,201):
        for j in (d-1,d):
            v=coefficient(d,d,j,1)
            if j==d:
                assert v==-2**d+(-1)**d*2**(d-1)
            elif d>3:
                assert v==-(d-2)*2**d+(-1)**d*(d+1)*2**(d-2)
            else:assert v==-18
            assert v<0
    print('single-degree end tests',396)

def ordinary_check(a):
    cases=endpoint=positive=strict=equal=0
    for n in range(a+1,2*a+2):
        for tail in range(n,2*a+2):
            D=tail-n
            for m in range(n,tail+1):
                for nu in partitions(tail-m,m,min(3,a-2)):
                    mu=(m,)+nu
                    if m+tail>a*a:continue
                    def M(r,c):
                        return ordinary(r,c,(r*c-tail,)+mu)
                    K=M(n,a)-M(n-1,a)
                    C=M(a,n)-M(a,n-1)
                    mid=sum(schur(beta,l,2,a-1) for beta in strips(mu,n)
                            for l in range(D//2+1))
                    assert K>=mid==C>=0,(a,n,mu,K,mid,C)
                    cases+=1
                    endpoint+=tail==2*a+1
                    positive+=mid>0
                    strict+=K>C
                    equal+=K==mid==C>0
    weight.cache_clear()
    return cases,endpoint,positive,strict,equal

if __name__=='__main__':
    triples()
    small()
    last()
    print('a increments at-boundary positive-middle strict positive-equality')
    for a in range(4,10):print(a,*ordinary_check(a),flush=True)
