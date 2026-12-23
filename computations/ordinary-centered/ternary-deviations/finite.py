"""Retain both finite caps, with q=a and r=2 in the original multiplicities."""
from math import log, sqrt
from exact import reference
from ratio import tau, rows, evaluate
assert __debug__


def product(n,d,M,Q):
    rows = [[[0]*(M+1) for _ in range(Q+1)] for _ in range(n+1)]
    rows[0][0][0] = 1
    for i in range(min(Q,d)+1):
        for v in range(min(M,d-i)+1):
            for k in range(1,n+1):
                for j in range(i,min(Q,k*d)+1):
                    x = rows[k][j]
                    y = rows[k-1][j-i]
                    for t in range(v,min(M,k*d-j)+1):
                        x[t] += y[t-v]
    return rows


def timesH(A,d,step=1):
    M,Q = len(A[0])-1,len(A)-1
    out = [[0]*(M+1) for _ in range(Q+1)]
    for i,row in enumerate(A):
        sums = row[:]
        for v in range(step,M+1):
            sums[v] += sums[v-step]
        for j in range(min((Q-i)//step,d)+1):
            tgt = out[i+j*step]
            delay = (d-j+1)*step
            for v,c in enumerate(sums):
                tgt[v] += c - (sums[v-delay] if v>=delay else 0)
    return out


def det(A,M,Q):
    return (A[Q][M]-A[Q][M-1]-A[Q-1][M+1]+A[Q-1][M-1]
            +A[Q-2][M+1]-A[Q-2][M])


def solve(a,B,q=None):
    if q is None:
        q=a
    b = a+1
    M,Q = B-2,q-2
    S = det(product(a,b-2,M+1,Q)[a],M,Q)
    d = a-2
    P = product(b,d,M+1,Q)
    # J_2 = z H_{d+2} + z^2/2 (H_{d+1}^2+H_{d+1}(x^2,u^2))
    #       - z(1+x+u)H_{d+1} + x + u + xu
    single = timesH(P[b-1],d+2)
    pair = timesH(timesH(P[b-2],d+1),d+1)
    twin = timesH(P[b-2],d+1,2)
    minus = timesH(P[b-1],d+1)
    J = [[0]*(M+2) for _ in range(Q+1)]
    for i in range(Q+1):
        for v in range(M+2):
            h = pair[i][v]+twin[i][v]
            assert h%2 == 0
            J[i][v] = single[i][v] + h//2 - minus[i][v]
            if v:
                J[i][v] += P[b][i][v-1] - minus[i][v-1]
            if i:
                J[i][v] += P[b][i-1][v] - minus[i-1][v]
            if i and v:
                J[i][v] += P[b][i-1][v-1]
    T = det(J,M,Q)
    if a<=6:
        tail = (q,)+(2,)*(a-3)
        lam = (a*b-B-sum(tail), B)+tail
        assert S==reference(lam,a,b) and T==reference(lam,b,a)
    return S,T


def main():
    print('q=a, r=2, g=1, no exceptional rows in source')
    print('a B S T uncapped-S uncapped-T tau^2 sqrt(2T/S) / W')
    for a in (5,6,8,10,14,18,22):
        B = int(a*a/(2*log(a)))
        S,T = solve(a,B)
        assert T>S>=0
        W = ((B-2)*(a-2))**(1/3)
        c = f'{tau*tau*sqrt(2*T/S)/W:.7f}' if S else 'undefined'
        s,t = evaluate(rows(B-1,a-2),B-2,a-2)
        assert (s,t)!=(S,T)
        print(a,B,S,T,s,t,c)


if __name__=='__main__':
    main()
