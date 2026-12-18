"""Compare both leading character formulas to the full mixed exterior recurrence."""
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'binary-holes'))
from holes import character,raw,colored,mixed
from edge import plus
assert __debug__


def leading(h,y,rho,K):
    v=[1]+[0]*K
    for m in (h,y):
        for j in range(1,m+1):
            plus(v,j)
    for i,width in enumerate(rho):
        for j in range(width):
            hook=width-j+sum(z>j for z in rho[i+1:])
            plus(v,hook)
    return [x-y for x,y in zip(v,[0]+v)]


def check(a,q,rho,l):
    b=a+q
    beta=(1,)*l
    p=sum(rho)
    R=a-p-l
    w=rho[0]
    W=max(w,2*w-3)
    n=sum(comb(v,2) for v in rho)
    size=a*(b-1)+l-p
    S=character(a,b-1,rho,beta)
    T=character(b,a-1,rho,(1,)*(q+l))
    h=R-W
    K=max(h+l+5,10)
    s=leading(p+l+q,l,rho,K)
    t=leading(p+l,l+q,rho,K)
    inside=strict=first=zero=boundary=mismatch=extra=diffmiss=extra_strict=0
    sample=None
    for k in S:
        B=(size-k)//2
        if B<w:
            continue
        j=B-comb(R,2)-n
        if j>=h:
            if j<=h+l:
                extra+=1
                assert T[k]-S[k]==t[j]-s[j]
                assert (T[k]>S[k])==(j>=l+1)
                extra_strict+=int(T[k]>S[k])
            if j==h+l+1:
                assert 0<=S[k]<=T[k]
                diffmiss+=int(T[k]-S[k]!=t[j]-s[j])
            if j==h:
                boundary+=1
                mismatch+=int(S[k]!=s[j] or T[k]!=t[j])
                if S[k]!=s[j] or T[k]!=t[j]:
                    sample=(a,q,rho,l,j,S[k],T[k],s[j],t[j])
            continue
        assert S[k]==(s[j] if j>=0 else 0)
        assert T[k]==(t[j] if j>=0 else 0)
        assert (T[k]>S[k])==(j>=l+1) and T[k]>=S[k]
        if j==l+1:
            assert T[k]-S[k]==1
            first+=1
        inside+=1
        zero+=int(j<0)
        strict+=T[k]>S[k]
    return [inside,strict,first,zero,boundary,mismatch,extra,diffmiss,extra_strict],sample


def main():
    totals=[0]*9
    trials=0
    examples=[]
    for p in [(1,),(2,),(3,),(4,),(1,1),(2,1),(2,2),(3,1),(1,1,1)]:
        for q,l in [(1,0),(2,0),(1,1),(2,1),(1,2),(3,0)]:
            for a in (8,10,12,16,20):
                if a-sum(p)-l<=max(p[0],2*p[0]-3):
                    continue
                tally,sample=check(a,q,p,l)
                trials+=1
                totals=[x+y for x,y in zip(totals,tally)]
                if sample and all(o[2]!=p for o in examples):
                    examples.append(sample)
            raw.cache_clear()
            colored.cache_clear()
    print('Groups',trials,'legal comparisons in range',totals[0],'strict',totals[1],
          'first gaps',totals[2],'negative-index zeros',totals[3])
    print('First excluded level checked',totals[4],'individual formula mismatches',totals[5])
    print('Further gap matches',totals[6],'of which strict',totals[8])
    print('Mismatches one beyond gap bound',totals[7])
    print('Excluded samples (a,q,rho,l,J,S,T,predicted-S,predicted-T)')
    for data in examples:
        print(data)
    assert totals[2]>20 and totals[5]>0
    edge_total=0
    for rho in [(2,),(3,),(2,1),(1,1)]:
        w=rho[0]
        W=max(w,2*w-3)
        p=sum(rho)
        for q,l in ((1,0),(2,0),(1,1),(2,1),(1,2)):
            a=p+l+W
            if a<2+len(rho)+l:
                continue
            size=a*(a+q-1)+l-p
            S=character(a,a+q-1,rho,(1,)*l)
            T=character(a+q,a-1,rho,(1,)*(l+q))
            for k in S:
                B=(size-k)//2
                J=B-comb(W,2)-sum(comb(v,2) for v in rho)
                if B>=w and J<=l:
                    assert T[k]==S[k]
                    edge_total+=1
    assert edge_total>0
    print('R equals W, equalities',edge_total)
    a,b,J=8,9,6
    B=J+comb(a-1,2)
    A=a*(b-1)-1-B
    lam=(A+1,B+1,2)+(1,)*(a-3)
    assert lam==(37,28,2,1,1,1,1,1) and sum(lam)==a*b
    actual=mixed(a,b-1,-1,(A,B,1),()),mixed(b,a-1,-1,(A,B,1),(1,))
    predicted=leading(2,0,(1,),J)[J],leading(1,1,(1,),J)[J]
    assert actual==(3,6) and predicted==(4,7)
    print('Worked example',lam,'J',J,'mixed',actual,'individual predictions',predicted)
    for u in range(1,101):
        a=4*u+4
        r=3*u+4
        second=2+comb(r,2)
        first=a*(a+1)-second-(a-2+u)
        assert first-second==7*u*u+10*u+2
    print('Illustration area checks',100)


if __name__=='__main__':
    main()

