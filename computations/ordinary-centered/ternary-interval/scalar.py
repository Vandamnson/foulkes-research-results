"""Exact checks on the principal specialization, increment and cap factors."""
from fractions import Fraction as R
from math import prod
from characters import complete, partitions, evaluate
assert __debug__


def principal(pi,L,x):
    k=len(pi)
    g=x**sum(i*v for i,v in enumerate(pi))
    for i,v in enumerate(pi):
        g*=prod(1-x**(L+1-i+t) for t in range(v))
        g/=prod(1-x**t for t in range(1,v+k-i))
        g*=prod(1-x**(v-pi[j]+j-i) for j in range(i+1,k))
    return g


def main():
    count=steps=positive=rows=equal=negative=0
    for x in (R(1,3),R(2,3),R(9,10)):
        for F in range(3,9):
            levels=[x**i for i in range(F+3)]
            h=complete(levels[:F+1],13)
            old=complete(levels[:F+2],13)
            for k in range(1,min(5,F+1)):
                for b in range(8):
                    for pi in partitions(b,k):
                        g=principal(pi,F,x)
                        if F<=4:
                            assert g==evaluate(pi+(0,)*(F+1-k),levels[:F+1])
                            count+=1
                        ratio=principal(pi,F+2,x)/g
                        # Each numerator interval changes at most twice at each end.
                        assert 1<=ratio<=(1-x**(F+2-k))**(-2*k)
                        steps+=1
                        # Crude lower bound of the form used in (35).
                        cost=x**sum(i*v for i,v in enumerate(pi))
                        cost*=(1-x**(F+2-k))**(k*k)*(1-x)**(k*(k-1)//2)
                        assert g>=cost*prod(h[t] for t in pi)
                        positive+=1
            for r in range(1,14):
                assert old[r-1]/h[r]==(1-x**r)/(1-x**(F+1))
                gap=(h[r]-old[r-1])/h[r]
                assert gap==(x**r-x**(F+1))/(1-x**(F+1))
                assert (gap>0)==(r<=F) and (gap==0)==(r==F+1)
                rows+=1
                equal+=gap==0
                negative+=gap<0
    print("principal vs tableaux",count)
    print("cap ratios",steps)
    print("lower bounds",positive)
    print("paired increments",rows)
    print("controls at r = F + 1",equal)
    print("controls with r > F + 1",negative)


if __name__=="__main__":
    main()
