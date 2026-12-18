"""Finite checks of the raw loss bounds before the large-parameter estimates."""
from dimensions import *
from finite_slice import reference
from math import isqrt

@cache
def free_dimension(rho,u):
    if not rho:
        h=[1]+[0]*u
        for i in range(2,u+1):
            for j in range(i,u+1):h[j]+=h[j-i]
        return h[u]
    return sum(reference(rho,u,d,2) for d in range(len(rho),sum(rho)+1))

@cache
def raw(j,rho,u,L=K):
    return sum(counts(j,rho,d,L,K)[u] for d in range(j+1))

@cache
def positive(j,rho,u):
    # For each pure site, remove one scalar unit.
    return sum(counts(j,rho,d,K,K)[u-j+d] for d in range(max(0,j-u),j+1))

def main():
    st=Counter()
    for p in range(2,9):
        for nu in parts(p,4,5):
            if nu[0]<2:continue
            for r in range(3):
                ext=extract(nu,r)
                if not ext:continue
                for j in range(3,9):
                    for u in range(8):
                        z=term(nu,r,j,u)
                        x=term(nu,r,j-1,u)
                        loss=sum(c*positive(j,rho,u) for rho,c in ext.items())
                        loss2=sum(c*positive(j-1,rho,u) for rho,c in ext.items())
                        assert 0<=z-x<=min(loss,loss2),(j,r,u,nu,z,x,loss,loss2)
                        st['one-site restrictions']+=1
                        st['positive one-site losses']+=int(z>x)
                        f=sum(c*free_dimension(rho,u) for rho,c in ext.items())
                        err=sum(c*sum(positive(h,rho,u) for h in range(j+1,u+sum(rho)+1)) for rho,c in ext.items())
                        assert 0<=f-z<=err
                        st['free algebra restrictions']+=1
                        st['positive free algebra losses']+=int(f>z)
                        for L in [1,2,4]:
                            fl=term(nu,r,j,u,L)
                            bad=sum(c*(raw(j,rho,u)-raw(j,rho,u,L)) for rho,c in ext.items())
                            assert z-fl<=bad
                            st['scalar truncations']+=1
                            st['positive scalar truncation losses']+=int(z>fl)
                        if r:
                            # Place the marks at the first empty level no higher than b.
                            b=isqrt(2*u)+1
                            assert b*(b+1)//2>u and u+r*b<=K
                            for d in range(min(j,p)+1):
                                source=sum(c*counts(j,rho,d,K,K)[u] for rho,c in ext.items())
                                if not source:continue
                                target=sum(counts(j+r,nu,d+r,K,K)[u+r*h] for h in range(b+1))
                                assert target>=source
                                st['nonempty marked level placements']+=1
            for a in range(5,11):
                N=a-1
                for J in range(5):
                    if J==0 and len(nu)==1:continue
                    A=sum(free_dimension(nu,t) for t in range(J+1))
                    A1=sum(c*free_dimension(rho,J+1) for rho,c in extract(nu,1).items())
                    assert A<=2*(J+1)*((p+1)*(J+1)+(J+1)**2)*A1
                    st['free reserve comparisons']+=1
                    R1=term(nu,1,a-1,J+1)
                    R2=term(nu,2,a-2,J+2)
                    for t in range(J+1):
                        Z=term(nu,0,a,t)
                        linear=sum(counts(N,nu,d,K,K)[t] for d in (p-1,p) if d<=N)
                        # All nonlinear terms at t<J are detected with at most t+1 grades.
                        bound=linear+(t+1)*R1
                        if t==J:
                            # Two nonlinear sites, or only one and the remainder multilinear.
                            # The latter can use either an unbounded marked grade shift
                            # or restriction by eliminating one further site.
                            bound=linear+t*R1+R2
                            for rho,c in extract(nu,1).items():
                                q=sum(rho)
                                upper1=free_dimension(rho,J+1)
                                upper2=sum(counts(N-1,rho,d,K,K)[J] for d in (q-1,q) if 0<=d<N)
                                bound+=c*min(upper1,upper2)
                        assert Z<=bound,(a,nu,t,J,Z,bound)
                        st['centered reserve comparisons']+=1
                        st['positive sharp centered estimates']+=int(Z==bound>0)
    for key,value in sorted(st.items()):print(key,value)

if __name__=='__main__':main()

