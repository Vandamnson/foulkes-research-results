"""Graded Pieri upper bounds from the order-five list. No rank test at (5,6)."""
from pathlib import Path
from collections import Counter,defaultdict
import sys
sys.path[:0]=[str(Path(__file__).resolve().parent.parent/'cartan-relations')]
from weights import K,pieri,schur
assert __debug__
def feasible(lam,r):
    a=len(lam)
    b=sum(lam)//a
    l=lam[-1]
    if r<l or r>b or r%2:return False
    delta=sum(lam[1:])-(a-1)*r
    if delta<0 or lam[0]<2*b-r:return False
    # Remove common first powers and all full determinants.
    s=r-l
    d=min(b-r,delta)
    h=sum(t>l for t in lam)
    if h==0:return s==0
    if h==1:return s==0
    if h<2 or (h-1)*d<s:return False
    if lam[h-1]-l<2*s-(h-2)*d:return False
    if h==a-1:
        e=max(0,s-(a-3)*d)
        if lam[h-1]-l<a*e:return False
    return True
def main():
    P=defaultdict(list)
    for nu in K:
        for lam,_ in pieri(nu,5):
            if lam[-1]:P[lam].append(nu)
    assert (len(P),sum(map(len,P.values())))==(184,339)
    X=schur(6,5,{(0,)*5:1})
    Y=schur(5,6,{(0,)*5:1})
    def summary(name,f):
        out={lam:[nu for nu in P[lam] if f(lam,nu)] for lam in P}
        zeros=[lam for lam,L in out.items() if X[lam] and not L]
        print(name,'strips',sum(map(len,out.values())),'zero bound with positive source',len(zeros),
              'sum capped by source',sum(min(len(L),X[lam]) for lam,L in out.items()))
        return out
    print('candidates',len(P),'positive source',sum(X[lam]>0 for lam in P))
    summary('unfiltered',lambda l,n:True)
    old=summary('previous last-row',lambda l,n: l[-1]-n[-1]>=l[-1]//2)
    new=summary('orders alone',lambda l,n:feasible(l,2 if n==K[0] else 4))
    base=summary('orders and source present',lambda l,n: X[l] and n in new[l])
    both=summary('orders and last-row',lambda l,n:n in new[l] and l[-1]-n[-1]>=max(1,l[-1]//2))
    def check(D):
        return (sum(bool(N) for l,N in D.items() if X[l]),
                sum(len(N) for l,N in D.items() if X[l]),
                sum(min(X[l],len(N)) for l,N in D.items()))
    assert check(base)==(96,147,132)
    assert check(both)==(85,109,100)
    print('both rules, on positive source',check(both))
    gone=sorted(l for l in P if X[l] and not new[l])
    print('newly excluded with positive source',sum(bool(old[l]) for l in gone))
    print('excluded by previous only with positive source',
          sum(X[l]>0 and not old[l] and bool(new[l]) for l in P))
    print('remaining positive-source shapes by last row and order')
    print(sorted(Counter((l[-1],2 if n==K[0] else 4) for l,N in base.items() for n in N[:1]).items()))
    assert not any(K[0] in N and len(N)>1 for N in base.values())
    assert all(X[l]<=Y[l] for l in P)
    for lam in sorted(l for l in P if X[l] and not both[l]):
        print(lam,'source',X[lam],'target',Y[lam],'predecessors',len(P[lam]),
              'order survivors',len(new[lam]),'previous last-row',len(old[lam]))
if __name__=='__main__':
    main()
