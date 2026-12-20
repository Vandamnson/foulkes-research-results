"""Exact matrix elements after averaging, using the highest-vector sum."""
from harmonic import *
from math import factorial



def functional(a,b,profile):
    # Highest projection of the product of b linear monomials in distinct
    # binary slots. Pairing divides the coefficient by the binomial norms.
    H=(a-2)*b
    p=[F(1)]
    for r in profile:
        q=[F(0)]*(len(p)+1)
        for j,c in enumerate(p):
            q[j]+=F(r,a)*c
            q[j+1]-=c
        p=q
    return sum(c/comb(H+1+j,j) for j,c in enumerate(p))


def check(a,h):
    b=h*a+1
    H=(a-2)*b
    initial=[a]*h+[0]*(b-h-1)
    receiver=(a-1,1)
    assert not functional(a,b,initial+[1])
    seen=Counter()
    result=F(0)
    # All retained slots, including those with no copies of the second letter.
    for r in set(initial):
        rest=initial.copy()
        rest.remove(r)
        for (p,q),c in energy(receiver,(a-r,r)).items():
            value=functional(a,b,rest+[p[1],q[1]])
            result+=initial.count(r)*c*value
            if r==a and p[1]>=2:
                seen[p[1]]+=c
    for j in range(2,a):
        assert seen[j]==F((-1)**j*comb(a,j),2*a*(j-1))
    base=F((-1)**(b-h-1)*(H+1)*factorial(b-h-1)*factorial(H+h-1),
           factorial(H+b-1))
    assert result/base==F(h*(a-2),2*a*a)
    return result/base


if __name__=="__main__":
    for a in range(3,14):
        print("a",a,"normalized pairings h=1,2,3,4",
              " ".join(str(check(a,h)) for h in [1,2,3,4]))
