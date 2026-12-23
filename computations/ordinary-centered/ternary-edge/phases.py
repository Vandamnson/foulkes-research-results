"""Numerical diagnostics of the shifted periods and the central strip."""
from math import ceil, cos, exp, floor, log1p, pi
from itertools import product
assert __debug__


def determinant(m):
    a,b,c = m[0]
    d,e,f = m[1]
    g,h,i = m[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def run(U,Y,w):
    # Use the trial s=t=1/3 and XY/a=2/9. Only the central strip is used.
    alpha = 1/U
    beta = w/(3*Y)
    X = U*w/3
    K = U*Y
    a = 4.5*X*Y
    change = [[1,0,-w],[0,1/Y,beta],[0,0,alpha]]
    assert abs(determinant(change)*K-1)<1e-12
    H = [[0.]*3 for _ in range(3)]
    strip = []
    for i in range(floor(Y/2)+1):
        v0 = U*(w-beta*i)
        for v in range(ceil(v0-U),floor(v0+U)+1):
            f = w-alpha*v-beta*i
            assert -1.000001<=f<=1.000001 and v>=0 and v+i<=a-1
            weight = exp(f)/(1+exp(f))**2
            p = (1,i/Y,-f)
            for r,s in product(range(3),repeat=2):
                H[r][s] += weight*p[r]*p[s]/K
            strip.append((v,i,weight,p))
    assert H[0][0]>0 and H[0][0]*H[1][1]>H[0][1]**2
    det = determinant(H)
    assert 1e-6<det<0.1
    trace = sum(H[i][i] for i in range(3))
    assert trace<1
    minimum = 1
    number = 0
    for y in product((0,0.001,-0.8,pi),(0,-0.007,1.5,pi*Y),
                     (0,0.003,-2.3,pi*U)):
        if not any(y):
            continue
        psi,phi,theta = (dot(row,y) for row in change)
        loss = 0
        for v,i,weight,p in strip:
            c = cos(dot(p,y))
            assert abs(c-cos(psi+phi*i+theta*v))<1e-6
            if 2*weight*(1-c)>=1:
                loss = float('inf')
                continue
            loss -= log1p(-2*weight*(1-c))/2
        minimum = min(minimum,loss/(K*min(1,dot(y,y))))
        number += 1
    assert minimum>1e-5
    # Finite difference on the actual angular variables.
    t = 0.0005
    for direction in ((1,0,0),(0,1,0),(0,0,1),(1,2,-2)):
        y = tuple(t*j for j in direction)
        psi,phi,theta = (dot(row,y) for row in change)
        exact = sum(dot(row,direction)*d for row,d in zip(H,direction))
        numerical = -sum(log1p(-2*wt*(1-cos(psi+phi*i+theta*v)))
                         for v,i,wt,_ in strip)/(K*t*t)
        assert abs(exact-numerical)<1e-6
    print(U,Y,w,len(strip),number,f'{det:.8f}',f'{minimum:.7f}')


if __name__=='__main__':
    print('U Y w sites phases scaled-determinant least-sampled-loss-ratio')
    for setting in ((11.3,6.1,8),(23.2,7.5,51),(75.8,13.8,80),
                    (53.7,20.4,700),(40.4,30.6,3700),(31.3,22.7,100000)):
        run(*setting)
