"""Height-three exact coefficients vs the shifted saddle, including equal parts."""
from itertools import permutations
from math import sqrt,exp,pi,comb,factorial,log
import numpy as np
assert __debug__


def exact_table(n,d):
    # Pack one of the two shortest weight coordinates, storing the other explicitly.
    # The longest coordinate follows by homogeneity.
    D=comb(d+2,2)
    B=comb(D+n-1,n)
    bits=B.bit_length()
    H=n*d//3+2
    mask=(1<<(bits*(H+1)))-1
    field=(1<<bits)-1
    grid=[[0]*(H+1) for _ in range(n+1)]
    grid[0][0]=1
    for y in range(d+1):
        for x in range(d-y+1):
            shift=bits*x
            for j in range(1,n+1):
                old,new=grid[j-1],grid[j]
                for v in range(y,min(H,(j-1)*d+y)+1):
                    new[v]+=(old[v-y]<<shift)&mask
    def exact(lam):
        val=0
        for p in permutations(range(3)):
            y=lam[1]+p[1]-1
            x=lam[2]+p[2]-2
            assert 0<=x<=H and 0<=y<=H
            z=(grid[n][y]>>(bits*x))&field
            sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            val+=sign*z
        assert 0<=val<=B
        return val
    return exact


def simplex(k):
    z,w=np.polynomial.legendre.leggauss(k)
    z=(z+1)/2
    w=w/2
    x,y=np.meshgrid(z,z)
    weights=(2*(1-x)*np.outer(w,w)).ravel()
    U=np.stack([x,(1-x)*y,(1-x)*(1-y)],axis=-1).reshape((-1,3))
    assert abs(weights.sum()-1)<1e-12
    return U,weights


E=np.array([[1,-1,0],[1,1,-2]]).T/np.sqrt([2,6])
assert np.linalg.norm(E.T@E-np.eye(2))<1e-14


def solve(target,k):
    U,w=simplex(k)
    h=np.zeros(3)
    for _ in range(30):
        prob=w*np.exp(U@h)
        prob/=prob.sum()
        mu=prob@U
        Z=(U-mu)@E
        cov=(Z.T*prob)@Z
        if np.linalg.norm(mu-target)<1e-14:
            assert abs(h.sum())<1e-11
            return h,np.linalg.det(cov)
        h+=E@np.linalg.solve(cov,E.T@(target-mu))
    raise AssertionError('tilt did not converge')


def tilted_character(n,d,h):
    # Independent evaluation by Newton recursion on the upper alphabet.
    W=np.array([(x,y,d-x-y) for y in range(d+1) for x in range(d-y+1)])
    eigenvalues=np.exp((W@h)/d)
    power=[0]+[(eigenvalues**j).sum() for j in range(1,n+1)]
    h_outer=[1]
    for j in range(1,n+1):
        h_outer.append(sum(h_outer[j-i]*power[i] for i in range(1,j+1))/j)
    return h_outer[n]


def estimate(n,d,lam):
    shifted=np.array(lam)+[1,0,-1]
    x=shifted/(n*d)
    h,B=solve(x,28)
    h1,B1=solve(x,19)
    assert np.linalg.norm(h-h1)<1e-10 and abs(B/B1-1)<1e-10
    delta=(h[0]-h[1])*(h[0]-h[2])*(h[1]-h[2])
    assert delta>0
    W=tilted_character(n,d,h)
    ans=W*exp(-(shifted@h)/d)*sqrt(3)*delta/(2*pi*n*d**5*sqrt(B))
    return ans


def run():
    print('n=d     shape fractions        log10(exact)    exact/saddle')
    for n in (6,12,18,24):
        d=n
        exact=exact_table(n,d)
        for p in [(4,4,4),(6,3,3),(6,4,2),(8,2,2)]:
            lam=tuple(n*d*t//12 for t in p)
            unrounded=exact(lam)
            z=estimate(n,d,lam)
            assert z>0
            print('%3d      (%d,%d,%d)/12         %11.4f       %10.6f'%
                      (n,*p,log(unrounded,10) if unrounded else float('-inf'),unrounded/z))


if __name__=='__main__':
    run()

