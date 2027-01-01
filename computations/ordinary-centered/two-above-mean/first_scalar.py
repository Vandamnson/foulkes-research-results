"""Two primitive multiplicities at the minimal hook, through s=28."""

assert __debug__

def verify(n):
    # Fixed site count and X,Y exponents.  Adjoining X^a Y^b with any
    # multiplicity uses increasing site order, including a=0 or b=0.
    w = [[[0]*(n+1) for _ in range(n+3)] for _ in range(n+1)]
    w[0][0][0] = 1
    for a in range(n+3):
        for b in range(n+1):
            if a+b == 0:
                continue
            for s in range(1,n+1):
                for i in range(a,n+3):
                    for j in range(b,n+1):
                        w[s][i][j] += w[s-1][i-a][j-b]

    p = [1]+[0]*n
    for i in range(2,n+1):
        for j in range(i,n+1):
            p[j] += p[j-i]
    for s in range(8,n+1):
        def weight(i,j):
            return w[s][i][j]-w[s][i-1][j]-w[s][i][j-1]+w[s][i-1][j-1]
        a,b,c = [weight(s+i,s-i) for i in range(3)]
        scalar = a-b-p[s]
        two = b-c-sum(p[s-i] for i in range(2,s+1))
        print(s, scalar, two)
        if s>=26:
            assert min(scalar,two)>=1

if __name__ == "__main__":
    verify(28)
