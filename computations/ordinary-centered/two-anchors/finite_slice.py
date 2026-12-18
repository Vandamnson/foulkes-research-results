"""Compare the finite full-support slice and cap upper estimates against exact plethysm.
Small cutoffs here are independent of the asymptotic ones.
"""
from spaces import *
from itertools import permutations

K=26
@cache
def series(tau,d,top,first):
    # X scalar exponent encodes the level before subtracting one per marked site.
    # first=1 gives B=A E, first=2 gives A.  top=0 removes the cap.
    if not tau:
        return (int(d==0),)+(0,)*K
    if d<=0 or d>sum(tau):return (0,)*(K+1)
    v=[0]*(K+1)
    # Newton's recurrence in the number of sites.
    for l in range(1,min(d,tau[0])+1):
        for y in product(*(range(t//l+1) for t in tau)):
            size=sum(y)
            if not size:continue
            high=(top-size) if top else K
            low=2 if size==1 else first-1
            if low>high:continue
            rest=tuple(sorted((x-l*t for x,t in zip(tau,y) if x>l*t),reverse=True))
            b=series(rest,d-l,top,first)
            for i,z in enumerate(b):
                if z:
                    for m in range(i+low*l,min(K+1,i+high*l+1),l):
                        v[m]+=z
    assert all(t%d==0 for t in v)
    return tuple(t//d for t in v)

@cache
def coeff(nu,d,top,first):
    v=[0]*(K+1)
    for pi in permutations(range(len(nu))):
        alpha=[x-i+pi[i] for i,x in enumerate(nu)]
        if min(alpha,default=0)<0:continue
        tau=tuple(sorted(filter(None,alpha),reverse=True))
        sign=(-1)**sum(x>y for i,x in enumerate(pi) for y in pi[i+1:])
        for j,t in enumerate(series(tau,d,top,first)):v[j]+=sign*t
    assert min(v)>=0
    return tuple(v)

def shift_diff(t,z):
    return (z[t] if 0<=t<len(z) else 0)-(z[t-1] if 0<t<=len(z) else 0)

def bounded(n,a,nu,t,d):
    e=n-d-2*nu[0]
    assert e>=0
    z=G(a-1,e)
    Y=coeff(nu,d,a,1)
    assert t+d<=K
    return sum(c*shift_diff(t+d-i,z) for i,c in enumerate(Y) if c)

Q=[1]+[0]*K
for j in range(2,K+1):
    for i in range(j,K+1):Q[i]+=Q[i-j]

@cache
def reference(nu,t,d,first):
    assert t+d<=K
    return sum(c*Q[t+d-i] for i,c in enumerate(coeff(nu,d,0,first)) if i<=t+d)

def main():
    stats=Counter()
    sample=None
    for a in range(5,13):
        for n in (a+1,a+2):
            for p in range(2,9):
                for nu in parts(p,min(4,a-2),4):
                    w=nu[0]
                    if w<2:continue
                    lim=min(n-2*w,p)
                    if lim<len(nu):continue
                    for m in range(max(w,a),min(20,a*a//2-p)+1):
                        j=m-n
                        if j+lim>K:continue
                        actual=mult(n,a,m,nu)-mult(n-1,a,m,nu)
                        loss=mult(a,n,m,nu)-mult(a,n-1,m,nu)
                        assert actual>=0 and loss>=0
                        F=A=B=0
                        for d in range(len(nu),lim+1):
                            f=bounded(n,a,nu,j,d)
                            r=reference(nu,j,d,1)
                            v=reference(nu,j,d,2)
                            assert r>=v>=0
                            F+=max(f,0)
                            A+=v
                            B+=r
                            assert actual>=F,(a,n,m,nu,d,actual,F)
                            if a-j>p+2*w+5 and n-d-2*w>=j+d and j+d<=a-1-w:
                                assert f==r
                                stats['exact untruncated summands']+=1
                            stats['summands']+=1
                            stats['negative finite differences']+=int(f<0)
                            stats['finite differences altered by truncation']+=int(f!=r)
                        # For the upper bound choose a cut below the last covered degree.
                        cut=min(a-2,lim)
                        lo=sum(reference(nu,j,d,2) for d in range(len(nu),cut+1))
                        hi=sum(counts(a-1,nu,d,K,K)[j] for d in range(max(cut,len(nu)),min(p,a-1)+1)) if j>=0 else 0
                        assert loss<=lo+hi
                        if j==0 and lim==p:assert actual>=F>=A
                        stats['increment pairs']+=1
                        stats['nonzero slice bounds']+=int(F>0)
                        stats['strict upper overcounts']+=int(lo+hi>loss)
                        stats['positive sharp slice bounds']+=int(F>0 and F==actual)
                        if F>lo+hi and loss and j>=0:
                            stats['strict certificates']+=1
                            if sample is None or F>sample[-1]:sample=(a,n,m,nu,actual,loss,lo,hi,F)
    for k,v in sorted(stats.items()):print(k,v)
    print('Example (a,n,m,nu,K,C,low upper,high upper,finite lower)',sample)

if __name__=='__main__':main()

