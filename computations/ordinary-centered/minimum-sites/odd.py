"""Checks the sharp odd-width maximum by strict doubles and horizontal Pieri."""
from collections import Counter
from functools import cache
from math import isqrt

def strict(d, maximum=None):
    if d==0:
        yield ()
        return
    if maximum is None or maximum>d:
        maximum=d
    if d>maximum*(maximum+1)//2:
        return
    for k in range(maximum,0,-1):
        for tail in strict(d-k,k-1):
            yield (k,)+tail

def double(beta):
    if not beta:return ()
    top=tuple(i+b for i,b in enumerate(beta,1))
    heights=tuple(t-1 for t in top)
    return top+tuple(sum(h>=j for h in heights) for j in range(len(beta)+1,beta[0]+1))

def horizontal(mu,t):
    def visit(i,z,prefix):
        if z==0:
            yield prefix+mu[i:]
            return
        if i==len(mu):
            if not i or mu[i-1]>=z:yield prefix+(z,)
            return
        room=mu[i-1]-mu[i] if i else z
        for s in range(min(z,room)+1):
            yield from visit(i+1,z-s,prefix+(mu[i]+s,))
    yield from visit(0,t,())

def frobenius(theta):
    arms=tuple(t-i for i,t in enumerate(theta,1) if t>=i)
    legs=tuple(sum(t>=i for t in theta)-i for i in range(1,len(arms)+1))
    return arms,legs

def counts(theta):
    a,b=frobenius(theta)
    s=h=0
    for x,y,z in zip(a,b,a[1:]+(-1,)):
        if not x>=y>=z:return (0,0)
        s+=1 if x==y else x-y-1
        h+=x>y>z
    return (int(s==3)+h*int(s==1),int(s==1))

def claimed(n,q):
    if n==4:return int(q>=7)
    if n<4 or q<5:return 0
    T=q*(q-1)//2
    if n>T+1:return 0
    if n>=T-1:return 1
    return min(isqrt(n)-1,(isqrt(1+4*(T-n))-1)//2)

def check(limit):
    stats=Counter()
    for n in range(3,limit+1):
        A=Counter();B=Counter()
        for size,step,out in [(n-1,3,A),(n,1,B)]:
            for beta in strict(size):
                for shape in horizontal(double(beta),step):
                    out[shape]+=1
        by_width=Counter()
        for theta in A.keys()|B.keys():
            u,v=counts(theta)
            assert (A[theta],B[theta])==(u,v),(n,theta,A[theta],B[theta],u,v)
            stats['strip coefficients']+=1
            if len(theta)<=n-2:
                assert u>=v,(theta,u,v)
                stats['admissible shapes']+=1
                by_width[theta[0]]=max(by_width[theta[0]],u-v)
        for q in range(3,2*n+5,2):
            if n*(q-2)<2*q+1:continue
            actual=max([0]+[v for k,v in by_width.items() if k<=q])
            assert actual==claimed(n,q),(n,q,actual,claimed(n,q),by_width)
            stats['sharp maxima']+=1
    print('through n =',limit,dict(stats))

if __name__=='__main__':check(29)
