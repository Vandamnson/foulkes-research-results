"""Locate changes for nu=(2) by updating the rectangle one row at a time."""
from math import log,pi,sqrt
from example import divide_1_minus, times_1_minus
from transition import pair


def changes(K):
    h = sqrt(6*K)/pi
    v = 3*log(h)-log(2)
    lo,hi = round(h*(v-1)), round(h*(v+1))
    refined = h*v-3*v*v/(2*pi**2)
    P = [1]+[0]*(K+2)
    G = P[:]
    previous = hit = None
    positive_steps = 0
    for a in range(1,hi+1):
        # G = G_{a-1,a-1}, P = P_{a-3} when a >= 3.
        if a>3:
            divide_1_minus(P,a-3)
        if a>=lo:
            assert a>=4 and 2*(K+a+1)+2<=a*a
            I = sum(P[K::-2])
            T = G[:]
            times_1_minus(T,a)
            divide_1_minus(T,2)
        times_1_minus(G,2*a-1)
        divide_1_minus(G,a)
        if a>=lo:
            J = T[K+2]-G[K+2]
            if K+1>=a:
                J -= T[K+1-a]-G[K+1-a]
            D = G[:]
            times_1_minus(D,2*a)
            divide_1_minus(D,a+1)
            J += D[K+1]-D[K]
            if a==lo:
                assert (I,J)==pair(K,a)
            diff = J-I
            if diff>=0 and hit is None:
                hit = a
                assert previous is not None and previous<0
                interpolation = a-1-previous/(diff-previous)
            if previous is not None and diff>previous:
                positive_steps += 1
            previous = diff
        times_1_minus(G,2*a)
        divide_1_minus(G,a)
    assert hit is not None and lo<hit<=hi
    assert positive_steps==hi-lo
    print(K,lo,hi,hit,"%.3f %.3f %.3f %.3f"%(h*v,refined,refined+1+9/pi**2,interpolation),positive_steps,hi-lo,flush=True)


if __name__=="__main__":
    assert __debug__
    print("K lo hi first_nonnegative leading refined with_constant interpolated positive_steps steps")
    for K in (256,512,1024,2048,4096):
        changes(K)
