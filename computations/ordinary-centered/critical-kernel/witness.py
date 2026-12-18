"""Integer checks for the relation of type (2n-2,2,1) and the extra five-site type."""
from evaluation import prod,Random
from increments import schur,strips
from direct import centered

def times(u,v):
    return tuple(a*b for a,b in zip(u,v))

def residuals(x,y,z):
    # Return D(YZ), D(Y^2), D(Y;YZ)-D(Z;Y^2), without divisions.
    n=len(x)
    prefix=[1]
    for v in x:prefix.append(prefix[-1]*v)
    suffix=[1]
    for v in reversed(x):suffix.append(suffix[-1]*v)
    u=[prefix[i]*suffix[n-1-i] for i in range(n)]
    def D(q):return sum(c*b for c,b in zip(u,q))
    value=0
    for i in range(n):
        left=prefix[i]
        for j in range(i+1,n):
            # Combine both possible ordered assignments.
            value+=left*suffix[n-1-j]*(y[i]*y[j]*(z[i]+z[j])-z[i]*y[j]**2-z[j]*y[i]**2)
            left*=x[j]
    return D(times(y,z)),D(times(y,y)),value

def test(x,y,z):
    n=len(x)
    a,b,c=residuals(x,y,z)
    # Donor polarization by direct expansion over the single Y or Z.
    def donor(l):
        return sum(u*prod(x[:i]+x[i+1:]) for i,u in enumerate(l))
    assert donor(y)*a-donor(z)*b-prod(x)*c==0
    if sum(x) or sum(y) or sum(z):return
    for i in range(-2,3):
        # Check both unipotent substitutions on the three residuals.
        shift=lambda v,u:tuple(k+i*h for k,h in zip(v,u))
        assert residuals(x,y,shift(z,y))==(a+i*b,b,c)
        assert residuals(x,shift(y,x),z)==(a,b,c+n*i*a)

def count():
    rng=Random(130541)
    tests=0
    for n in range(5,41):
        x=(1,)*(n-1)+(1-n,)
        y=(1,-1)+(0,)*(n-2)
        z=(0,)*n
        assert residuals(x,y,z)[1]==-2*(n-1)
        test(x,y,z)
        for i in range(12):
            def row():
                r=tuple(rng.randrange(-5,6) for j in range(n-1))
                return r+(-sum(r) if i%2==0 else rng.randrange(-5,6),)
            test(row(),row(),row())
        tests+=13
    print('integer configurations',tests,'nonzero witnesses',36)
    beta=list(strips((7,4),5))
    terms=[sum(schur(b,l,2,6) for l in (1,2,3)) for b in beta]
    assert beta==[(6,),(5,1),(4,2)] and terms==[4,1,3]
    u,v=[centered(n,(7,4)) for n in (4,5)]
    assert (u,v)==(4,10) and sum(terms)-(v-u)==2
    print('five sites (7,4) source, target, forced loss',sum(terms),v-u,2)

if __name__=='__main__':count()
