"""The three direction test and the degree cost of a moving wedge."""
from math import comb, isqrt
from itertools import combinations
from collections import Counter

P = 10009
assert __debug__ and all(P%i for i in range(2,isqrt(P)+1))


def exterior_insert(j,S):
    if j in S:
        return 0,()
    return (-1)**sum(k<j for k in S),tuple(sorted(S+(j,)))


def rank(cols):
    piv={}
    for c in cols:
        c={i:w%P for i,w in c.items() if w%P}
        while c:
            i=min(c)
            t=c[i]
            if i not in piv:
                piv[i]={j:w*pow(t,-1,P)%P for j,w in c.items()}
                break
            for j,w in piv[i].items():
                d=(c.get(j,0)-t*w)%P
                if d:
                    c[j]=d
                else:
                    c.pop(j,None)
    return len(piv)


def joint(a,r):
    for S in combinations(range(a+1),r):
        C=Counter()
        # Binary basis x^(a-i)y^i, s=(1,t). Compute tau_s wedge iota_s.
        for t in (0,1,3):
            for l,i in enumerate(S):
                for j in range(a+1):
                    sg,Q=exterior_insert(j,S[:l]+S[l+1:])
                    if sg:
                        C[t,Q]+=sg*(-1)**l * t**i * comb(a,j)*(-t)**(a-j)
        yield C


def moving(n,l,d):
    # Wedge by (1,z,...,z^(n-1)) on polynomial l-vectors of degree d.
    for S in combinations(range(n),l):
        for b in range(d+1):
            col={}
            for j in range(n):
                s,T=exterior_insert(j,S)
                if s:
                    col[T,b+j]=s
            yield col


def choose(n,i):
    return comb(n,i) if 0<=i<=n else 0


if __name__=='__main__':
    for a in (4,6,8):
        tab=[]
        for r in range(1,a+1):
            ker=comb(a+1,r)-rank(joint(a,r))
            assert ker==choose(a-2,r)+choose(a-2,r-3)
            tab.append(ker)
        print('even',a,'triple kernel by wedge degree',tab)
    for a in (3,5,7):
        ker=comb(a+1,2)-rank(joint(a,2))
        bare=choose(a-2,2)
        print('odd',a,'wedge two',ker,'without the three directions',bare)
        assert ker>bare
    for n in range(2,10):
        tight=0
        for l in range(1,n):
            for d in (n-l-1,n-l):
                c=comb(n,l)*(d+1)
                ker=c-rank(moving(n,l,d))
                if d==n-l-1:
                    assert ker==0
                else:
                    assert ker>0
                    tight+=1
        print('interpolation dimension',n,'sharp cases',tight)
