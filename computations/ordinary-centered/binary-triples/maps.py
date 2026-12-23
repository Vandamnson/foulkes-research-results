"""Check the bracket test and all binary weights in the restriction sequences."""
from bounds import G, comb, add, Counter
assert __debug__


def family(M,c,P,J,K):
    if not 0<=J<=c-K+1:
        return Counter()
    out = Counter()
    e = M*c-P-K*J
    assert e>=0
    # Multiply by the long string using first differences.
    g = G(J,c-K-J+1)
    cum = 0
    for i in range(len(g)+e):
        if i<len(g):
            cum += g[i]
        if i>e:
            cum -= g[i-e-1]
        out[i+K*J+comb(J,2)] = cum
    return out


def times_bracket(poly,a,b):
    out = Counter()
    for t,v in poly.items():
        for i,k in ((a,1),(b,-1)):
            u = list(t)
            u[a+b-i] += 1
            out[tuple(u)] += k*v
    return {key:v for key,v in out.items() if v}


def slice_witness(c,D):
    # First quotient after dividing by [X,Y]^2, with degrees D-2,c-2,c.
    d = {(0,0,0):1}
    for i in (0,0,1):
        d = times_bracket(d,i,2)
    out = Counter()
    for (x,y,z),v in d.items():
        if x+y==1:
            out[z] += ((D-2-x)*y-x*(c-2-y))*v
    assert out=={2:2*(c-2)-(D-2)} and out[2]<0


def main():
    counts = witness = 0
    for M in range(9,16):
        for c in range(9,26):
            for P in (2*M,4*M,4*M-3):
                slice_witness(c,M*c-P)
                witness += 1
                for K in (1,2,3):
                    for J in range(c+2):
                        left = family(M,c,P,J,K)
                        right = family(M,c,P,J,K+1)
                        add(right,family(M+1,c,P+2*K,J-1,K+1),K)
                        assert left==right
                        counts += 1
    print("full weight identities for bracket restriction",counts)
    print("nonzero forbidden slice coefficients",witness)


if __name__=="__main__":
    main()
