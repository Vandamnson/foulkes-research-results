"""Check the scalar and transverse counts for the distributed shear.

We compare a Pieri deletion recursion based on cycle traces with an
independent enumeration of multisets followed by a Weyl alternant.
"""
from functools import cache
from collections import Counter
from itertools import product,permutations
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'two-anchors'))
from spaces import counts,parts,interlace,centered
K=18

@cache
def remove(nu):
    return tuple(r for r in interlace(nu,len(nu)+1) if r!=nu)

@cache
def positive(nu,d,e,L):
    if d<0 or d>sum(nu) or d<len(nu):return (0,)*(K+1)
    c=list(counts(e+d,nu,d,L,K))
    for rho in remove(nu):
        h=sum(nu)-sum(rho)
        if h>d:continue
        for i,z in enumerate(positive(rho,d-h,e,L)):c[i]-=z
    assert min(c)>=0
    return tuple(c)

@cache
def weight(tau,d,L):
    if not tau:return (int(d==0),)+(0,)*K
    if d<=0 or sum(tau)<d:return (0,)*(K+1)
    v=[0]*(K+1)
    for ell in range(1,d+1):
        for mon in product(*(range(t//ell+1) for t in tau)):
            h=sum(mon)
            if not h:continue
            rc=tuple(sorted((n-x*ell for n,x in zip(tau,mon) if n>x*ell),reverse=True))
            for i,c in enumerate(weight(rc,d-ell,L)):
                if not c:continue
                for j in range(i+int(h==1)*ell,min(i+L*ell,K)+1,ell):
                    v[j]+=c
    assert all(c%d==0 for c in v)
    return tuple(c//d for c in v)

def weyl(nu,d,L):
    c=[0]*(K+1)
    for pi in permutations(range(len(nu))):
        t=[x+pi[i]-i for i,x in enumerate(nu)]
        if min(t,default=0)<0:continue
        sign=(-1)**sum(x>y for i,x in enumerate(pi) for y in pi[i+1:])
        tau=tuple(sorted(filter(None,t),reverse=True))
        for i,v in enumerate(weight(tau,d,L)):c[i]+=sign*v
    return tuple(c)

def check():
    st=Counter()
    for p in range(9):
        for nu in parts(p,4,8):
            for d in range(len(nu),p+1):
                for L in (0,1,2,5,K):
                    v=positive(nu,d,0,L)
                    assert v==weyl(nu,d,L),(nu,d,L)
                    st['coefficients checked with the alternant']+=len(v)
                    st['nonzero alternant coefficients']+=sum(x>0 for x in v)
                for rho in remove(nu):
                    c=p-sum(rho)
                    if c>d:continue
                    l=d-c
                    for e in (0,3):
                        for i,u in enumerate(positive(rho,l,e,K)[:9]):
                            if not u:continue
                            # Put one h_c on a vacant positive level.
                            h=isqrt(2*i)+1
                            v=sum(positive(nu,l+1,e+c-1,K)[i+j] for j in range(1,h+1))
                            assert u<=v,(nu,rho,d,e,i,u,v)
                            st['single marked block bounds']+=1
                            if c>=2:
                                q=c//2
                                # Shift all other Y-positive sites up by one.
                                assert i+l<=K
                                v=positive(nu,l+q,e+c-q,K)[i+l]
                                assert u<=v,(nu,rho,d,e,i,u,v)
                                st['paired block bounds']+=1
                                st['odd blocks using a triple']+=c%2
    for k,v in sorted(st.items()):print(k,v)

def gain():
    st=Counter()
    best=None
    for a in range(4,11):
        N=a-1
        for p in range(2,9):
            for nu in parts(p,min(a-2,4),7):
                w=nu[0]
                for H in (1,2):
                    for J in range(0,9):
                        m=a+1+J
                        if w>m:continue
                        mu=(m,)+nu
                        D=centered(a+1,mu)-centered(a,mu)
                        assert D>=0
                        st['centered gains']+=1
                        combined=old=0
                        for d in range(len(nu),min(N,p)+1):
                            u=J+2+d-(2*H+w+4+w%2)
                            if u>=0:old=max(old,counts(N,nu,d,H,K)[u])
                            e=N-d
                            f=min(w,max(0,e-H))
                            g=w-f
                            B=2*H+4+g+g%2
                            v=m-e-B
                            if v<0:continue
                            data=positive(nu,d,e-f,H) if f else counts(N,nu,d,H,K)
                            term=data[v]
                            assert 0<=term<=D,(a,nu,H,m,D,d,v,term)
                            st['individual lower bounds']+=1
                            if not term:continue
                            st['positive individual bounds']+=1
                            st['positive bounds with both kinds of pivots']+=int(0<f<w)
                            st['positive bounds with only free pivots']+=int(f==w)
                            st['positive bounds beyond half width']+=int(2*w>a)
                            combined=max(combined,term)
                        if combined>old:
                            st['strict improvements at a single count']+=1
                            if best is None or combined>best[-1]:best=(a,m,nu,H,D,old,combined)
    for k,v in sorted(st.items()):print(k,v)
    print('Example a,m,nu,H,D,best previous single count,best new single count',best)
if __name__=='__main__':check();gain()

