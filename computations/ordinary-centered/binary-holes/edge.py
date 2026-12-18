"""Test the extreme weight identity and its nonnegative steps at c=1."""
from math import comb
from holes import character,colored,raw
assert __debug__


def plus(P,h):
    for j in range(h,len(P)):
        P[j]+=P[j-h]


def steps(p,l,q,K):
    d=[0]*(K+1)
    for u in range(l,min(l+p,l+q)):
        v=p+2*l+q-u
        assert v>=u+2
        row=[int(i==u+1) for i in range(K+1)]
        for j in range(2,u+2):
            plus(row,j)
        for j in range(1,v+1):
            if j!=v-u-1:
                plus(row,j)
        d=[x+y for x,y in zip(d,row)]
    return d


def direct(p,l,q,K):
    out=[0]*(K+1)
    for a,b,sg in ((p+l,q+l,1),(p+q+l,l,-1)):
        v=[1]+[0]*K
        for r in (a,b):
            for j in range(1,r+1):
                plus(v,j)
        for j in range(K+1):
            out[j]+=sg*(v[j]-(v[j-1] if j else 0))
    return out


def check_edge(a,q,p,l):
    b=a+q
    beta=(1,)*l
    S=character(a,b-1,p,beta)
    T=character(b,a-1,p,(1,)*(l+q))
    f=sum(p)
    r=f+l
    idx=sum(comb(v,2) for v in p)
    M=r*(a-r)+f*(a-2)-2*idx+(l+q)*a
    K=a//4
    assert not any(S[k] or T[k] for k in S if k>M)
    gap=steps(f,l,q,K)
    for i,v in enumerate(p):
        for j in range(v):
            h=v-j+sum(w>j for w in p[i+1:])
            plus(gap,h)
    for j in range(K+1):
        k=M-2*j
        assert 0<=gap[j]==T[k]-S[k],(a,q,p,l,j,gap[j],T[k]-S[k])
    return K+1,sum(t>0 for t in gap)


if __name__=='__main__':
    total=cases=positive=0
    for p in range(1,12):
        for q in range(1,12):
            for l in range(8):
                s=steps(p,l,q,80)
                assert s==direct(p,l,q,80) and min(s)>=0
                cases+=1
                total+=len(s)
    print('Nonnegative denominator identities',cases,'coefficients',total)
    count=0
    for a in (24,36,48):
        for q,p,l in ((1,(1,),0),(2,(1,),0),(3,(2,),0),
                      (1,(1,),1),(1,(2,1),0),(2,(1,1),1)):
            n,t=check_edge(a,q,p,l)
            count+=n
            positive+=t
            raw.cache_clear()
            colored.cache_clear()
    print('Actual extreme weights',count,'positive gaps',positive)

