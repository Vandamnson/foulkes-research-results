"""Endpoint tests when n+u is small or u+v+s is small."""
from rays import *
from collections import Counter
sys.path.insert(0,"../common-roots")
from cluster import G

def parameters(r):
    return ((3,r,r,1-r),(4,r-1,r+1,-r-1),
            (3,r-2,r+3,-r-9),(4,r-2,r+3,-r-13))

def cases():
    seen=set()
    for r in range(3,18):
        for h,t,M,beta in parameters(r):
            n=t-1;H=h-1;K=M-H
            for u in range(1,16-n):
                for s in range(K+1):
                    item=n,u,s,h if s else H
                    if item not in seen:
                        seen.add(item)
                        yield item

def prefix(t):
    return tuple(range(1,t+1))

def items(case,tail):
    n,u,s,h=case
    i=u+s
    W=n+i+h
    eps=int(s>0)
    gamma=s+h-eps
    # The numerator lists are evaluated at v+offset.
    I=prefix(W)
    J=prefix(W) if tail else (1,)+prefix(W-1)
    yield 1,0,0,I,J,G(n,i)
    I=tuple([s+j for j in prefix(n)]+[n+s+h+j for j in prefix(u)])
    J=tuple(sorted(prefix(n)+prefix(u)))
    if tail:
        if n+u==1:
            assert gamma*2>W and 2*gamma*(200-u)>W*200+n*i-W
            return
        yield -1,gamma,-gamma*u,I,J,(1,)
    else:
        yield -1,eps,-eps*u,I,(1,)+J,(1,)
        yield 1,gamma,W-gamma*u,I,(1,)+J,(1,)

def check(slope,alpha,A,L,first=12):
    # Coefficient inequality up to 2j <= slope*v+alpha.
    n=slope
    U=n*L+alpha
    den=16*n
    assert U>0 and L>0 and n>=3
    D=max(len(J)-2 for sign,s,c,I,J,F in A)
    common=lcm(*(roots(J)[2] for sign,s,c,I,J,F in A))
    groups=[[0]*(D+1) for i in range((n+1)//2)]
    work=[]
    for sign,s,c,I,J,F in A:
        p,e,q=roots(J)
        scale=common//q
        top=[v*den**(D-j) for j,v in enumerate(p)]
        for i,row in enumerate(counts(I)):
            m=i+s
            low=min(row)+c
            high=max(row)+c+len(F)-1
            if 2*m>n:
                assert (n-2*m)*L+alpha<2*low,(m,n,L,alpha,low)
                continue
            work.append((m,c,J,row,F,scale,low,high))
            if 2*m==n:continue
            # Shift moments for the subset and fixed polynomial separately.
            mom=[0]*len(p)
            for shift,num in row.items():
                z=16*m*alpha-den*(c+shift)
                b=num
                for j in range(len(p)):
                    mom[j]+=b
                    b*=z
            if len(F)>1:
                extra_mom=[sum(t*(-den*k)**j for k,t in enumerate(F)) for j in range(len(p))]
                mom=[sum(comb(k,j)*extra_mom[j]*mom[k-j] for j in range(k+1))
                     for k in range(len(p))]
            group=groups[m]
            for j in range(len(p)):
                group[j]+=sign*(-1)**i*scale*U**j*sum(comb(h,j)*mom[h-j]*top[h]
                                                       for h in range(j,len(p)))
    for lo,hi in [(first,16)]+[(16*i,min(16*i+16,8*n)) for i in range(1,(n+1)//2)]:
        out=[[0]*(D+1) for _ in range(D+1)]
        for m in range(lo//16+1):
            V=vectors(D,lo-16*m,hi-16*m)
            for j,g in enumerate(groups[m]):
                if not g:continue
                for k,w in enumerate(V[j]):out[j][k]+=g*w
        E=[0]*(D+1)
        for m,c,J,row,F,scale,low,high in work:
            if 16*m>hi and (hi-16*m)*U+16*m*alpha<den*low:continue
            p,e,q=roots(J)
            if 16*m>lo:
                assert hi<=16*m
                cap=((hi-16*m)*U+16*m*alpha)//den
                if cap>=low:
                    vals=short(J,cap-low)
                    bound=[0]
                    for t in vals:bound.append(max(bound[-1],t))
                    E[0]+=scale*q*den**D*sum(v*a*bound[1+cap-c-shift-j]
                          for shift,v in row.items() if cap>=shift+c
                          for j,a in enumerate(F[:cap-shift-c+1]))
                continue
            offset=((lo-16*m)*U+16*m*alpha)//den
            if high>offset:
                a=penalty(J)
                while len(a)<=high-offset:a.append(max(a[-1],abs(value(p,-len(a)))))
                E[0]+=scale*den**D*sum(v*z*a[shift+c+j-offset]
                            for shift,v in row.items() if shift+c+len(F)-1>offset
                            for j,z in enumerate(F) if shift+c+j>offset)
            upper=(hi-16*m)*U+max(16*m*alpha-den*low,0)
            num=sum(row.values())*sum(F)
            for j,x in enumerate(e):
                if x:E[j]+=scale*num*x*upper**j*den**(D-j)
        v=[0]*(D+1)
        for j in range(D,-1,-1):
            for k in range(D+1):v[k]+=out[j][k]-E[j]*comb(D,k)
            if min(v)<0:
                return lo,hi,j,[k for k,t in enumerate(v) if t<0][:3]
    return True

def anchor(case,tail,L):
    n,u,s,h=case
    W=n+u+s+h
    alpha=n*(u+s)+(-W if tail else W-1)
    assert 12*(W*L+alpha)<=16*W*(L-u)
    if W<=4:
        assert s==0 and 2*h*(L-u)>(W-1)*L+n*u and 2*h>W-1
        if tail:
            # The shifted term is out of range, and the first term is unimodal.
            return True
        terms=[(1,0,0,(0,)+prefix(W),(1,)+prefix(W),G(n,u))]
        for sg,a,c,I,J,F in list(items(case,False))[1:]:
            terms.append((sg,a+int(sg>0),c-W*int(sg>0),I,J,F))
        assert 12*((W+1)*L+n*u-1)<=16*(W+1)*(L-u)
        return check(W+1,n*u-1,terms,L)
    return check(W,alpha,tuple(items(case,tail)),L)

def large_n():
    total=0
    for S in range(3,16):
        for case in products(S):
            if case[0] or not case[-1]:continue
            I,J,N=lists(case,1000)
            m=N-1000
            n=len(I)+1
            alpha=sum(I)-sum(J)+m
            assert 12*(n*50+alpha)<=16*n*50
            assert check(n,alpha,[(1,0,0,I,J,(1,))],50) is True
            total+=1
    print("large n products",total)

def run(L=350,quick=False):
    for W in range(3,37):
        group=[c for c in cases() if sum(c)==W]
        if quick and W>11:group=group[:2]+group[-2:]
        failed=[]
        for case in group:
            for tail in (False,True):
                r=anchor(case,tail,L)
                if r!=True:failed.append((case,tail,r))
        print("W",W,"pairs",len(group),"failed",len(failed),failed[:3],flush=True)
        assert not failed
    large_n()

if __name__=='__main__':run(350,'--quick' in sys.argv)
