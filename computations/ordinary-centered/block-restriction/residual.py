"""Check the adjacent reduction by direct weights, without using its identity to compute X."""
from argparse import ArgumentParser
from characters import partitions,free,centered,strips,ordinary,weight,cache

@cache
def delta(p,mu):
    return centered(p,mu)-centered(p-1,mu)

@cache
def product_h(p,mu):
    return sum(free(t) for t in strips(mu,p))

@cache
def skew(mu,shape):
    # A product s_(q,n) P_{|mu|-q-n} via Jacobi-Trudi.
    q,n=shape
    return (sum(product_h(n,v) for v in strips(mu,q))
            -sum(product_h(n-1,v) for v in strips(mu,q+1)))

def check(n,t,mu):
    p=n-1
    L=sum(mu)
    def M(j,c):
        return ordinary(j,c,(j*c-L,)+mu)
    K=M(n,p)-M(p,p)
    C=M(p,n)-M(p,p)
    U=delta(n,mu)
    loss=sum(delta(p,v) for q in range(n,n+t+2) for v in strips(mu,q))
    sq=[skew(mu,(2*n-i,i)) for i in range(n+1)]
    assert min(sq)>=0
    even=sum(sq[::2])
    odd=sum(sq[1::2])
    later=sum(product_h(n,v) for q in range(n+1,n+t+1) for v in strips(mu,q))
    inner=sum(centered(p-1,v) for v in strips(mu,n))
    assert K==U-loss and C==inner-odd-later
    kernel=sum(skew(mu,(q,n)) for q in range(n,n+t+1))
    domain=sum(centered(p,v) for v in strips(mu,n))
    assert 0<=kernel<=domain
    X=U-domain+kernel-even
    Z=0
    for q in range(n+1,n+t+2):
        for v in strips(mu,q):
            z=delta(p,v)-product_h(p,v)
            assert z>=0
            if sum(v)==p:assert z==0
            if sum(v)==p+1:assert z==int(v==(p-1,2))
            Z+=z
    assert X>=Z and K-C==X-Z,(mu,X,Z,K,C)
    return X,Z

def main(details):
    print('n t shapes automatic nonzero-cost sum-X sum-cost equal')
    for n in range(6,10):
        for t in range(n-5):
            results=[]
            for m in range(n+1,2*n+t+1):
                for rest in partitions(2*n+t-m,m,2):
                    mu=(m,)+rest
                    x,z=check(n,t,mu)
                    results.append((x,z))
                    if details:
                        lam=(n*(n-1)-sum(mu),)+mu
                        print('case',n,t,lam,'X',x,'cost',z,'gap',x-z)
            x,z=zip(*results)
            print(n,t,len(x),z.count(0),len(z)-z.count(0),sum(x),sum(z),
                  sum(a==b for a,b in results),flush=True)
            weight.cache_clear()

if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--details',action='store_true')
    main(parser.parse_args().details)
