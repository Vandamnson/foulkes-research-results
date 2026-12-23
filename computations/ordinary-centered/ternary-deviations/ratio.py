"""Exact S,T when all caps are inactive in (5). Numeric comparison with (2)."""
from math import sqrt
assert __debug__
tau = 1.2020569031595942854**(1/3)


def rows(M,Q):
    # P = prod_{v+i>=1} 1/(1-x^v u^i). Logarithmic derivative in u.
    p = [1]+[0]*M
    for i in range(1,M+1):
        for j in range(i,M+1):
            p[j] += p[j-i]
    table = [p]
    for i in range(1,Q+1):
        total = [0]*(M+1)
        for k in range(1,i+1):
            # Contribution P u^k/((1-u^k)^2 (1-x^k)) in row i.
            a = table[i-k][:]
            for j in range(2,i//k+1):
                line = table[i-j*k]
                a = [x+j*y for x,y in zip(a,line)]
            for j in range(k,M+1):
                a[j] += a[j-k]
            total = [x+y for x,y in zip(total,a)]
        assert all(t%i==0 for t in total)
        table.append([t//i for t in total])
    return table


def slow(M,Q):
    p = [[0]*(M+1) for _ in range(Q+1)]
    p[0][0] = 1
    for i in range(Q+1):
        for v in range(M+1):
            if i+v:
                for j in range(i,Q+1):
                    for k in range(v,M+1):
                        p[j][k] += p[j-i][k-v]
    return p


def J2(v,i):
    # H=1/((1-x)(1-u)). For a single deficit letter of exponent 2 the
    # coefficient is (H^2+H(x^2,u^2))/2 - (x+u)H + x+u+xu.
    if min(v,i)<0:
        return 0
    return ((v+1)*(i+1)+(v%2==i%2==0))//2 - (v>0) - (i>0) + int(
        (v,i) in ((1,0),(0,1),(1,1)))


def evaluate(table,M,Q):
    # Delta = 1-x-u/x+xu+u^2/x-u^2
    det = [(0,0,1),(1,0,-1),(-1,1,-1),(1,1,1),(-1,2,1),(0,2,-1)]
    S = sum(e*table[Q-i][M-v] for v,i,e in det)
    T = sum(e*sum(p*J2(M-v-h,Q-i-k)
                  for k,row in enumerate(table[:Q-i+1])
                  for h,p in enumerate(row[:M-v+1]))
            for v,i,e in det)
    assert T>S>0
    return S,T


def main():
    assert rows(17,11)==slow(17,11)
    print('r=2, g=1, gamma=beta=empty, a=M+Q+10')
    print('M Q digits(S) digits(T) tau^2 sqrt(2T/S) / W')
    for M,Q in ((16,8),(48,18),(112,36),(256,72),(600,144)):
        # Then n,d exceed M+Q+4. Every occupied nonempty site costs at
        # least one letter and the triangular degree constraints are inactive.
        S,T = evaluate(rows(M+1,Q),M,Q)
        print(M,Q,len(str(S)),len(str(T)),f'{tau*tau*sqrt(2*T/S)/(M*Q)**(1/3):.7f}')


if __name__=='__main__':
    main()
