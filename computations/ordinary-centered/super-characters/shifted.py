"""Exact shifted-character expansion for two odd letters, in binary weight coordinates."""
from adjacent import G,add,mul,wedge,clean,direct,ordinary,coeff,partial,hw,cache
from collections import Counter

@cache
def schur(i,p,r):
    # S_(r-i-1,p-i) U_i
    return clean(add(mul(G(i,r-i-1),G(i,p-i)),mul(G(i,r-i),G(i,p-i-1)),-1))

@cache
def ext(i,u,v):
    # transverse (u,v) in exterior algebra of U_(i-3) tensor E
    return clean(add(mul(wedge(i-3,u),wedge(i-3,v)),mul(wedge(i-3,u+1),wedge(i-3,v-1)),-1))

def summands(a,b,m,n):
    # transverse highest weight (m,n)
    for k in range(1,n+1):
        for j in range(min(b-a,k)):
            p=a-k+j+1
            r=b-j
            for i in range(m-k+2,p+1):
                shift=2*p*r-a*b-i*(a+b-m-n)
                term=mul(mul(schur(i,p,r),G(i-2,k)),ext(i,m-k,n-k))
                if term:yield k,j,i,shift,term

def collect(terms):
    weights=Counter()
    for k,j,i,shift,term in terms:
        for h,c in enumerate(term):
            weights[shift+len(term)-1-2*h]+=c
    return weights

def centered(weights):
    if not weights:return ()
    top=max(weights)
    assert min(weights)==-top
    ans=tuple(weights[i] for i in range(top,-top-1,-2))
    assert ans==ans[::-1] and sum(ans)==sum(weights.values())
    return ans


@cache
def kernel(i,a,b):
    if min(a,b)<i:return ()
    vec=Counter()
    for h in range(b-i+1):
        for m,c in enumerate(mul(G(i,a-i),G(i-1,b-h-i))):
            vec[a*h+m]+=c
    return tuple(vec[j] for j in range(max(vec)+1))

def telescoping():
    count=0
    for a in range(2,12):
        for b in range(a+1,a+7):
            for i in range(1,a+1):
                assert kernel(i,a,b)==kernel(i,b,a)
                for k in range(1,b+1):
                    out=Counter()
                    for e,c in enumerate(kernel(i,a,b-k)):out[a*k+e]+=c
                    for e,c in enumerate(kernel(i,a-k,b)):out[b*k+e]-=c
                    for j in range(min(b-a,k)):
                        p,r=a-k+j+1,b-j
                        if p>=i:
                            # Lowest exponent in the uncentered Schur polynomial is p-i.
                            for e,c in enumerate(schur(i,p,r)):out[a*b-p*r+p+e]-=c
                    assert not any(out.values()),(a,b,i,k)
                    count+=1
    print("kernel telescoping comparisons",count,flush=True)

def finite():
    total=cycle=outside=inside=0
    for a in range(2,12):
        for b in range(a+1,a+6):
            for m in range(1,b):
                for n in range(1,m+1):
                    nu=(2,)*n+(1,)*(m-n)
                    ts=list(summands(a,b,m,n))
                    vals=collect(ts)
                    calc=centered(vals)
                    assert min(vals.values(),default=0)>=0
                    assert len(calc)<=a*b-m-n-3 or not calc
                    for k,j,i,shift,term in ts:
                        assert min(hw(term).values())>0
                    assert clean(add(direct(b,a,nu),direct(a,b,nu),-1))==calc,(a,b,m,n)
                    total+=1
                    if a<=7 and b<=9 and m<=5:
                        assert clean(add(ordinary(b,a,nu),ordinary(a,b,nu),-1))==calc
                        cycle+=1
                    if m<=a-2:
                        centers=[t[3] for t in ts]
                        threshold=min(max(centers),-min(centers))
                        assert max(centers)==a*b-(m+1)*(a+b-m-n)+(n-1)*max(0,b-a-m-n)
                        if n==1:assert min(centers)==-a*(a-m-1)
                        for u in range((a*b-m-n)%2,a*b-m-n-3,2):
                            if u+1>=threshold:
                                outside+=1
                                assert vals[u]>=vals[u+2]
                            else:inside+=1
                    assert min(hw(calc).values(),default=0)>=0
            coeff.cache_clear()
            partial.cache_clear()
    print("character comparisons by involution",total)
    print("independent ordinary cycle comparisons",cycle)
    print("individual inequalities in shift range, length at most a",outside)
    print("individual inequalities outside shift range, length at most a",inside)

if __name__=='__main__':
    assert __debug__
    telescoping()
    finite()

