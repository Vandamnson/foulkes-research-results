"""Two expansions for the count boundary, plus a direct greedy strip audit."""
from itertools import product
from math import exp, expm1, fsum, log, log1p, sqrt


def cutoff(R,B):
    h=log(R*B)
    return min(sqrt(B*h)/R,h/sqrt(R*B))


def by_cycle(R,B,xi):
    # Two equal scaled prices, X=(exp(-1/R),exp(-1/B)).
    # Add all nonzero modes except the two singletons.
    H=g=var=loss=0.
    for l in range(1, int(36*R)+1):
        u=exp(-l/R)
        v=exp(-l/B)
        # Avoid subtracting the empty and singleton terms from a number near 1.
        den=1/((-expm1(-l/R))*(-expm1(-l/B)))
        weight=(u*u+u*v+v*v-u*v*(u+v))*den
        x=l*xi
        a=exp(-x)
        H+=a*weight/l
        g+=a*weight
        var+=a*weight*l
        loss+=weight*(-expm1(-x)-x*a)/l
    return H,g,var,loss


def by_mode(R,B,xi):
    def rows(i):
        for j in range(max(2-i,0),1+int(48*B)):
            w=exp(-(i/R+j/B))
            p=exp(-xi)*w
            yield -log1p(-p),p/(1-p),p/(1-p)**2,-log1p(-w)
    totals=(tuple(map(fsum,zip(*rows(i)))) for i in range(1+int(48*R)))
    H,g,var,H1=map(fsum,zip(*totals))
    return H,g,var,H1-H-xi*g


def check():
    cases=0
    for R,B in ((3,3),(8,4),(12,5),(14,14)):
        for xi in (0.,.02,cutoff(R,B),1.2):
            a=by_cycle(R,B,xi)
            b=by_mode(R,B,xi)
            for x,y in zip(a,b):
                assert abs(x-y)<2.e-11*(1+abs(x))
                cases+=1
    print("Two evaluations of log product, count, variance and loss",cases)
    print("R   B   xi0   variance*xi0^2/log(N)   loss/B")
    for k in (4,6,8,10,12,14,16):
        R=2**k
        B=R
        xi=cutoff(R,B)
        _,_,var,loss=by_cycle(R,B,xi)
        print(R,B,"%.9f %.7f %.7f"%(xi,var*xi**2/log(R*B),loss/B))
        assert loss>=0 and var>0
    # Even the large finite approximations need not have small losses.
    assert loss/B<.6
    h=log(R*B)
    earlier=min(sqrt(B*h),h**2)/R
    old=by_cycle(R,B,earlier)[3]/B
    print("Last loss/B with the earlier cutoff %.7f"%old)
    assert loss/B<old
    # Test both alternatives in (9), including unbalanced scales.
    for R,B in ((512,14),(4096,28),(65536,70)):
        xi=cutoff(R,B)
        _,_,var,loss=by_cycle(R,B,xi)
        assert xi==sqrt(B*log(R*B))/R
        assert xi**2*var>0 and loss>0
        print("Axis branch",R,B,"%.9f %.7f %.7f"%(xi,var*xi**2/log(R*B),loss/B))


def strips():
    count=tied=exact=0
    for mu in ((16,16,11),(18,14,9),(19,13,13),(14,14,14)):
        for tail in (0,2):
            caps=[u-v for u,v in zip(mu,mu[1:]+(tail,))]
            for prices in ((1,2,3),(1,1,4),(2,3,3)):
                options=[]
                for r in product(*(range(t+1) for t in caps)):
                    options.append((sum(r),sum(i*j for i,j in zip(r,prices))))
                for n in range(5,12):
                    for v in range(1,n+1):
                        left=n-v
                        r=[]
                        for b in caps:
                            r.append(min(b,left))
                            left-=r[-1]
                        assert left==0
                        base=sum(i*j for i,j in zip(r,prices))
                        assert base==min(cost for size,cost in options if size==n-v)
                        for j in range(n,mu[0]+1):
                            cost=min(val+(j-size)*prices[-1] for size,val in options if size<=j)
                            assert cost-base>=(j-n+v)*prices[0]
                            exact+=cost-base==(j-n+v)*prices[0]
                            count+=1
                            tied+=len(set(mu))<3
    print("Greedy comparisons, repeated lengths, sharp inequalities",count,tied,exact)


if __name__=="__main__":
    check()
    strips()
