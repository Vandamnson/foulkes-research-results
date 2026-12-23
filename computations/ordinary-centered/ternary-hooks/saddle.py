"""Finite diagnostics of (8), the mean radius in (19), and (22)."""
from math import exp,log,log1p,pi,prod,sqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ternary-edge'))
from family import column, table
assert __debug__
J = range(3)


def det(a):
    return sum(a[0][i]*(a[1][(i+1)%3]*a[2][(i+2)%3]-
                        a[2][(i+1)%3]*a[1][(i+2)%3]) for i in J)


def solve(a,v):
    d = det(a)
    assert d>0
    return [det([[v[i] if j==r else a[i][j] for j in J]
                 for i in J])/d for r in J]


def moments(c,k,T):
    # Positive generating functions V and h_k. T contains log(z),log(x),log(u).
    w,h,r = T
    val = 0.
    mu = [0.]*3
    H = [[0.]*3 for _ in J]
    B = []
    for i in range(c+1):
        for v in range(c-i+1):
            if i+v:
                B.append((v,i,exp(h*v+r*i)))
            if i+v<c:
                f = exp(w+h*v+r*i)
                val += log1p(f)
                p = f/(1+f)
                d = (1,v,i)
                for m in J:
                    mu[m] += p*d[m]
                    for l in J:
                        H[m][l] += p*(1-p)*d[m]*d[l]
    # For a complete symmetric function, the derivatives of log(W)
    # are sums of power series in y. Extract the coefficients by convolution.
    p = [0.]
    dp = [[0.]*3]
    ddp = [[[0.]*3 for _ in J]]
    complete = [1.]
    for j in range(1,k+1):
        a = [0.]*3
        D = [[0.]*3 for _ in J]
        P = 0.
        for v,i,m in B:
            y = m**j
            P += y
            a[1] += y*v
            a[2] += y*i
            D[1][1] += j*y*v*v
            D[2][2] += j*y*i*i
            D[1][2] += j*y*v*i
        D[2][1] = D[1][2]
        p.append(P)
        dp.append(a)
        ddp.append(D)
        complete.append(sum(p[t]*complete[j-t] for t in range(1,j+1))/j)
    grad = [[sum(dp[t][i]*complete[j-t] for t in range(1,j+1)) for i in J]
            for j in range(k+1)]
    V = [[sum(ddp[t][i][l]*complete[k-t]+dp[t][i]*grad[k-t][l]
              for t in range(1,k+1))/complete[k]
          -grad[k][i]*grad[k][l]/complete[k]**2 for l in J] for i in J]
    for i in J:
        mu[i] += grad[k][i]/complete[k]
    return val+log(complete[k]),mu,H,V,B


def find(c,k,N,M,Q):
    goal = [N,M,Q]
    def evaluate(T):
        f,mu,H,V,B = moments(c,k,T)
        return (f-sum(t*n for t,n in zip(T,goal)),
                [mu[j]-goal[j] for j in J],H,V,B)
    T = [0.,-N/M,-N/Q]
    for iteration in range(70):
        f,u,H,V,B = evaluate(T)
        if max(map(abs,u))<1e-7:
            assert T[2]<T[1]<0 and max(map(abs,T))<30
            return T,f,H,V,B
        cov = [[H[i][j]+V[i][j] for j in J] for i in J]
        delta = solve(cov,u)
        for p in range(45):
            T1 = [s-d/2**p for s,d in zip(T,delta)]
            if T1[2]<T1[1]<0 and evaluate(T1)[0]<=f+1.e-11:
                T = T1
                break
        else:
            raise ValueError((T,delta,goal))
    raise ValueError('no convergence')


def radius(B,k):
    lo,hi = 0.,1/max(m for _,_,m in B)
    for _ in range(48):
        y = (lo+hi)/2
        if sum(y*m/(1-y*m) for _,_,m in B)<k:
            lo = y
        else:
            hi = y
    assert abs(sum(y*m/(1-y*m) for _,_,m in B)-k)<1e-6
    return y


def diagnostic(c,k,N,M,Q):
    assert 2*M+Q+N<=(N+k-1)*c
    T,f,H,V,B = find(c,k,N,M,Q)
    # Compare a finite difference of the actual log gradient with its covariance.
    for i in J:
        a = moments(c,k,[s+(i==j)*1.e-5 for j,s in enumerate(T)])[1]
        b = moments(c,k,[s-(i==j)*1.e-5 for j,s in enumerate(T)])[1]
        for j in J:
            assert abs((a[j]-b[j])/2.e-5-H[i][j]-V[i][j])<1.e-4
    z,x,u = map(exp,T)
    y = radius(B,k)
    C = 1/prod(1+y*t/z for t in (1,x,u))
    A = (1-x)*(1-u)*(1-u/x)*exp(f)/sqrt((2*pi)**3*det(H))
    G = column(N,k,c,M,Q)-column(N,k-1,c,M,Q)
    table.cache_clear()
    trace = sum(solve(H,V[i])[i] for i in J)
    assert trace>=0 and G>0
    count = sum(z<y*t for t in (1,x,u))
    print(c,k,N,M,Q,G,count,f'{z:.5g}',f'{y:.5g}',f'{exp(-trace/2):.5f}',f'{G/(C*A):.5f}')
    return count


if __name__=='__main__':
    print('c k N M Q G poles z y Jensen diagnostic')
    grid = [(10,3,6,17,8),(13,7,6,24,10),(15,9,5,26,12),
            (16,12,4,36,20),(18,13,5,44,18),(20,5,12,45,15),
            (20,5,12,36,6),(24,4,15,60,8),(18,15,3,46,26)]
    counts = [diagnostic(*row) for row in grid]
    assert set(counts)=={0,1,2,3}
    # Separately check a shape at the exact minimum of M+3Q.
    # Positivity of the weight of larger-cost sets forbids a finite stationary point.
    cheap = [(v,i) for v in range(7) for i in range(3) if v+3*i<=6]
    assert len(cheap)==12 and sum(v+3*i for v,i in cheap)+5==32+3*6
    assert column(12,5,20,32,6)-column(12,4,20,32,6)==1
    print('exact cost minimum, no finite stationary point, gain 1')
