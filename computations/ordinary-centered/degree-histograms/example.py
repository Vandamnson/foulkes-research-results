"""A finite independent weight count for a=32, m=w=33 and all b>32."""


def count(n, least, cap, xlim, ylim):
    # Coefficients of a product of geometric series, unbounded repetition.
    stride = ylim+1
    plane = stride*(xlim+1)
    v = [0]*(plane*(n+1))
    v[0] = 1
    for i in range(min(xlim, cap)+1):
        for j in range(max(0,least-i), min(ylim,cap-i)+1):
            step = plane+i*stride+j
            for r in range(1,n+1):
                for x in range(i,xlim+1):
                    start = r*plane+x*stride
                    for k in range(start+j,start+stride):
                        v[k] += v[k-step]
    return lambda x,y: v[n*plane+x*stride+y]


def multiplicity(outer,inner):
    W = count(outer,0,inner,34,33)

    def diff(i,j):
        return W(i,j)-W(i-1,j)-W(i,j-1)+W(i-1,j-1)

    return diff(33,33)-diff(34,32)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    bounded = count(31,1,5,34,33)
    left, right = bounded(21,33), bounded(34,20)
    upper = count(31,0,33,0,33)(0,33)
    print("Two weights, pair difference, upper on Z",left,right,left-right,upper)
    assert (left,right,upper) == (2206100,2041712,10141)
    S,T = multiplicity(32,33),multiplicity(33,32)
    print("S, T at b=33, gap, pair lower bound on gap",S,T,T-S,left-right-upper)
    assert (S,T) == (2137322867,2138572660)
    assert T-S >= left-right-upper == 154247
