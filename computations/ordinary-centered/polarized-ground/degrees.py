"""Check the range, the moving hooks and the two invariant degrees."""
from random import Random
assert __debug__
rng=Random(833238)


def family():
    total=0
    for d in range(3,75):
        m=d+d%2
        L=4*d
        for g in (0,1,d,d*d,3*d*d+4):
            for r in (0,1,2,10):
                c=m*(8*g+4*d+2)+L*r
                a,b=c-d,c-1
                sig=(g+1,2*g+d-1)
                theta=(g+d+1,2*g+d-1)
                # Store a hook by first part and number of trailing ones.
                assert sum(sig)==3*g+d and sum(theta)==3*g+2*d
                assert c*(a-1)-sum(sig)+sum(theta)==a*b
                assert sig[1]+theta[1]+2<=a-1 and a>=sum(theta)+sig[0]
                assert g+2*(g+d)==sum(theta) and 2*g+(g+d)==sum(sig)
                assert 2*g+d+sum(sig)+sum(theta)+1==8*g+4*d+1
                assert b%2 and b-a==d-1 and c-m*(8*g+4*d+1)==m+L*r
                assert len({(i,r-i) for i in range(r+1)})==r+1
                assert 2*(2*d)==(2*d-2)+(2*d+2)==L and 2*d-2>=m and (2*d-2)%d!=0
                total+=1
    return total


def budgets():
    total=0
    for _ in range(100000):
        g=rng.randrange(1000)
        d=rng.randrange(2,120)
        e=rng.randrange(2*g+d+1)
        ell=rng.randrange(2*g+d-e+1)
        h=g+ell
        v=h+d-e
        if v<0 or (ell==0 and g>0): continue
        k=rng.randrange(ell,(v+g)//2+1)
        R=8*g+4*(d-e)+1
        K=h+v+k+1
        m=d+d%2
        c=m*(R+1)
        assert K<=(v+g)//2+h+v+1<=R
        assert c-m*K>=m and (c-m*K)%2==0
        assert k*d+v-h+e==d*(k+1)
        assert c-d>=v+(g+1 if ell else 0)
        total+=1
    return total


if __name__=='__main__':
    print(family(),"moving hook parameters")
    print(budgets(),"degree tests with relaxed constraints")
