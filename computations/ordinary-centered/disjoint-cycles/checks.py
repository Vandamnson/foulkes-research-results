"""Exact finite norm bounds for the deletion quotients and chain products."""
from gas import model,shapes,char,Q,comb,cache
from math import log,log1p


def children(lam):
    for i,x in enumerate(lam):
        if i+1<len(lam) and x==lam[i+1]: continue
        yield lam[:i]+((x-1,) if x>1 else ())+lam[i+1:]


def check(F,eps,X,z,limit):
    A,B,activity,trace=model(F,eps,X,z)

    @cache
    def J(lam,nu):
        return trace(lam,nu)/(char(lam,(1,)*sum(lam))*char(nu,(1,)*sum(nu)))

    @cache
    def err(p,v,color):
        # Use 2 for all earlier inverse bounds, exactly as in the proof.
        red,blue=color,1-color
        return sum(comb(p-red,r-red)*comb(v-blue,s-blue)*2**(r+s-1)
                   *sum(map(abs,activity(r,s).values()))
                   for r in range(red,p+1) for s in range(blue,v+1))

    max_bound=max_error=Q(0)
    points=edges=0
    for n in range(limit+1):
        for p in range(n+1):
            v=n-p
            for lam in shapes(p):
                for nu in shapes(v):
                    a=J(lam,nu)
                    assert a>0
                    points+=1
                    for color in range(2):
                        smaller=(((k,nu) for k in children(lam)) if color else
                                 ((lam,k) for k in children(nu)))
                        for small in smaller:
                            actual=abs(a/J(*small)-1)
                            bound=err(p,v,color)
                            assert actual<=bound<Q(1,2)
                            max_bound=max(max_bound,bound)
                            max_error=max(max_error,actual)
                            edges+=1
    print('sign',eps,'F',F,'z',z,'points',points,'edges',edges,
          'max error %.8f, max bound %.8f'%(float(max_error),float(max_bound)))


def singleton():
    # An exterior singleton Schur coefficient at a flat alphabet of G modes.
    # Its normalized value for a single row is prod(1-i/G, i=0,...,m-1).
    for t in (4,8,16,32):
        G=t**4
        m=t**3
        l=sum(log1p(-i/G) for i in range(m))
        assert l<=-m*(m-1)/(2*G)
        print('G',G,'m',m,'log singleton ratio %.7f, final deletion error %.7f'%
              (l,(m-1)/G))


if __name__=='__main__':
    for eps in (-1,1):
        check(80,eps,(1,1),Q(1,4),9)
        check(96,eps,(1,1),2,9)
        check(14,eps,(Q(19,20),Q(18,19),Q(20,21)),Q(3,4),5)
    singleton()

