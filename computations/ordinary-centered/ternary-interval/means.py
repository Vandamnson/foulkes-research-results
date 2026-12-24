"""Numerical stress tests of the two different roundings in Section 7.1."""
from math import ceil, exp, expm1, floor, fsum, log, log1p
assert __debug__


def level_sum(k,L,alpha):
    def R(j):
        return j/expm1(alpha*j) if alpha*j<500 else 0.
    return fsum(R(i)-R(L+i) for i in range(1,k+1))


def trial(X,s,L,w):
    alpha=s/X
    fug=[w*exp(-alpha*i) for i in range(L+1)]
    mu=fsum(t/(1-t) for t in fug)
    value=fsum(i*t/(1-t) for i,t in enumerate(fug))
    var=fsum(t/(1-t)**2 for t in fug)
    kstar=log((1-fug[-1])/(1-w))/alpha
    k=floor(mu+0.5)
    assert kstar-1e-8<=mu<=kstar+w/(1-w)+1e-8
    assert var<=mu+mu**2+1e-8
    logprob=k*log(w)+fsum(log1p(-t) for t in fug)
    logprob+=fsum(log1p(-exp(-alpha*(L+i)))-log(-expm1(-alpha*i)) for i in range(1,k+1))
    # A conservative polynomial bound from the two one-sided second moments.
    assert -log(256*(1+mu)**5)<=logprob<=1e-8
    expected=level_sum(k,L,alpha)
    # Error from the two decreasing sums, a unimodal sum, and the shift.
    R=kstar/expm1(alpha*kstar) if kstar>0 else 1/alpha
    assert abs(expected-value)<=(5/alpha+R*w/(1-w))*(1+1.e-8)
    return abs(expected-value)/X,abs(k-kstar),-logprob


def main():
    runs=0
    for X in (4,16,64,256):
        values=[trial(X,s,ceil(t*X),w) for s in (0.3,1.,3.) for t in (0.7,3.5,12.)
                for w in (0.001,0.1,0.5,0.8,0.99,0.9999,1-1/(X*X))]
        runs+=len(values)
        print("X",X,"max derivative difference %.4f, count shift %.2f, negative log mass %.4f"
              %tuple(max(column) for column in zip(*values)))
    print("floating point trials",runs)


if __name__=="__main__":
    main()
