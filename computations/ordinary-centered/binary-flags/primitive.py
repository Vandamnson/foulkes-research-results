from difference import *
from functools import cache
@cache
def P(a,b,lam,T):
 if b<0 or lam[-1]<0 or any(i<j for i,j in zip(lam,lam[1:])):return 0
 return coefficient(pleth(*((b,a) if T else (a,b)),len(lam)),lam)
@cache
def F(a,b,lam,T,j):
 if not j:return P(a,b,lam,T)
 sub=(lam[0]-a+j-1,lam[1]-j+1)+lam[2:]
 return F(a,b,lam,T,j-1)-F(a,b-1,sub,T,j-1)
def omega(j,nu):
 return ((j+1)*sum(nu)+sum(max(j+1-2*i,0)*r for i,r in enumerate(nu)))//2
def examine(a,b,h,verbose=False):
 report=Counter()
 for lam in partitions(a*b,h):
    A,B,*nu=lam
    m=A-B; t=nu[0]; p=sum(nu)
    for j in range(1,min(a,6)+1):
       C=j*(j-1)//2
       M=sum(max(a-2*i,0) for i in range(j))
       if m<M-1 or B-t<C-1:continue
       S,T=[F(a,b,lam,k,j) for k in (False,True)]
       assert T>=0,(a,b,lam,j,S,T)
       report['tested',j]+=1
       if S>T:
           if verbose and not report['failed',j]: print('failed',a,b,lam,j,S,T,flush=True)
           report['failed',j]+=1
       if b<t+j-1:continue
       if B+sum(nu[:j-1])<j*b-C:
          assert S==0,(a,b,lam,j,S,T)
          report['zerotest',j]+=1
       if B+sum(nu[:j])<(j+1)*b-C-(j-1):
          assert S>=0,(a,b,lam,j,S,T)
          report['onetest',j]+=1
       if j<a and b>=B-j*b+omega(j,nu):
          assert S<=T,(a,b,lam,j,S,T)
          report['stable',j]+=1
          report['nontrivial',j]+=int(S>0)
 return report
if __name__=='__main__':
 R=Counter()
 for h in (3,4):
    for a in range(3,9 if h==3 else 6):
        for b in range(a,a+(8 if h==3 else 4)):
            R+=examine(a,b,h,True)
            if b==a+1:print('done',a,b,h,flush=True)
        P.cache_clear();F.cache_clear();pleth.cache_clear()
 for k in sorted(R):print(*k,R[k],flush=True)
