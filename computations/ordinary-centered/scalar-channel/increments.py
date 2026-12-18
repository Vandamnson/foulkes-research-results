"""Compare the lifting estimate (A3) to independent finite plethysm differences."""
from functools import cache
from itertools import product,permutations,combinations_with_replacement
from direct import ordinary,centered,horizontal,weight
from collections import Counter

@cache
def z(n,t,mu):
    return sum(centered(n,x) for x in horizontal(mu,t))

@cache
def strip(mu,i):
    # Horizontal removals of size i.
    if i==0:return (mu,)
    if not mu or i<0 or i>mu[0]:return ()
    return tuple(tuple(x for x in tau if x)
                 for tau in product(*(range(y,x+1) for x,y in zip(mu,mu[1:]+(0,))))
                 if sum(tau)==sum(mu)-i)

def terms(s,t,nu):
    # G_1 = sum h_i, i>=2. In G_2 use h_i h_j for i<j and
    # Sym^2(Sym^i) = sum_{l even} s_(2i-l,l). Use Jacobi-Trudi in two rows.
    def twice(i,j):
        return sum(z(s-2,t+2,tau) for u in strip(nu,i) for tau in strip(u,j))
    x=z(s,t,nu)
    y=sum(z(s-1,t+1,tau) for i in range(2,nu[0]+1) for tau in strip(nu,i))
    g=sum(twice(i,j) for i in range(2,nu[0]+1) for j in range(i+1,nu[0]+1))
    for i in range(2,nu[0]+1):
        for l in range(0,i+1,2):
            g+=twice(2*i-l,l)-twice(2*i-l+1,l-1)
    assert min(x,y,g)>=0
    return x,y,g

def check(a,n,m,nu):
    w=nu[0]
    s=a+1-w-4
    L=a-w-1
    t=m-n
    if not (s>=3 and t>=0 and t+2<=L and 2*(t+s)<=4*L
            and 2*m+sum(nu)<=a*(n-1)):return
    mu=(m,)+nu
    def M(j,c):return ordinary(j,c,(j*c-sum(mu),)+mu)
    K=M(n,a)-M(n-1,a)
    C=M(a,n)-M(a,n-1)
    counts=terms(s,t,nu)
    cost=z(a-1,t,nu)
    assert K>=sum(counts) and cost>=C and C>=0
    return K,C,counts,cost

def leading():
    # Scalar part of (A1) in a small model with every selected site marked
    # by a Y letter. Expand the products, test symmetry and distinguish
    # every leading term inside the same d, v, L.
    trials=0
    for d in range(3,7):
        for v in range(3):
            alpha=[u[::-1] for u in combinations_with_replacement(range(v+1),d) if sum(u)==v]
            for L in range(3*v,3*d+1):
                seen=set()
                for y in combinations_with_replacement(range(4),d-v):
                    if sum(y)!=L-3*v:continue
                    pi=(3,)*v+y[::-1]
                    for u in alpha:
                        expanded=Counter(tuple(i+j for i,j in zip(a,b))
                                         for a in set(permutations(u)) for b in set(permutations(pi)))
                        top=max(expanded)
                        assert top[v:]==pi[v:] and top not in seen
                        assert all(top[h]==u[h]+pi[h] for h in range(d))
                        assert all(expanded[t]==expanded[tuple(sorted(t))] for t in expanded)
                        seen.add(top)
                        trials+=1
    return trials

if __name__=='__main__':
    print('leading products',leading(),flush=True)
    print('a n examples positive first extra second extra strict certificates')
    hits=Counter()
    for a in range(8,13):
        for n in [a+1,a+2]:
            values=[]
            for m in [n,n+1]:
                for nu in ((1,),(2,),(2,1),(2,2),(3,),(3,1),(3,2),(3,3),(4,),(4,2),(4,4)):
                    res=check(a,n,m,nu)
                    if res is None:continue
                    K,C,counts,cost=res
                    values.append((K>0,counts[1]>0,counts[2]>0,sum(counts)>cost))
                    if counts[2]>0:hits[a,n,m,nu]=(K,C,counts,cost)
            print(a,n,len(values),*(sum(x) for x in zip(*values)),flush=True)
        weight.cache_clear()
    print('sample a,n,m,nu and K,C,(three lower contributions),upper bound on C')
    for key in list(hits)[::max(1,len(hits)//5)]:print(key,hits[key])
    assert hits
