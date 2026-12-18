"""Skew columns, permutation separators, and Pieri capacities in Sections 4 and 9."""
from itertools import combinations,permutations,combinations_with_replacement
from math import factorial,prod
from random import Random
from direct import det,centered

def separator(k):
    # R_j is the sum of squares of the i-row minors that use row j.
    rng=Random(k+99)
    sets=moves=traces=0
    for i in range(1,k):
        for _ in range(60):
            mat=[[rng.randrange(-23,24) for j in range(k)] for a in range(k)]
            if not det(mat):continue
            mat.append([-sum(row[j] for row in mat) for j in range(k)])
            minors={rows:det([mat[t][:i] for t in rows])**2
                    for rows in combinations(range(k+1),i)}
            R=sum(minors.values())
            d=[sum(v for rows,v in minors.items() if j in rows) for j in range(k+1)]
            if len(set(d))==k+1:break
        assert len(set(d))==k+1 and len(mat)==k+1 and sum(d)==i*R>0
        assert prod(d[j]-d[l] for j,l in combinations(range(k+1),2))
        sets+=1
        for perm in permutations(range(k+1)):
            if all(j==l for j,l in enumerate(perm)):continue
            j=next(j for j,l in enumerate(perm) if j!=l)
            assert perm[j]>j
            # Evaluate the vanishing factor, using the original array of
            # d_l as the constants and a separate permuted array of R_j.
            values=[d[h] for h in perm]
            assert any(values[j]-d[h]==0 for h in range(j+1,k+1))
            moves+=1
        for offset in range(3):
            tau=tuple(k*(k+1)*(j<i)+offset*(k-j) for j in range(k))
            assert centered(k+1,tuple(filter(None,tau)))>0
            traces+=1
    assert moves==sets*(factorial(k+1)-1)
    return sets,moves,traces

def shapes(k,M):
    return [p[::-1] for p in combinations_with_replacement(range(M+1),k)]

def skew(beta,rho):
    k=len(beta)
    tau=[0]*k
    prev={}
    for i,x in enumerate(beta):
        last=k
        for j in range(x,rho[i],-1):
            letter=i-sum(t>=j for t in rho)
            # Zero-based entry. Reverse row reading checks the lattice word.
            assert 0<=letter<=last
            if j in prev:assert prev[j]+1==letter
            tau[letter]+=1
            assert not letter or tau[letter-1]>=tau[letter]
            last=prev[j]=letter
    assert sum(tau)==sum(beta)-sum(rho)
    assert tau[0]-tau[-1]>=min(rho[0],beta[1])-rho[1]

def capacity(beta,sigma):
    return beta[0]+sum(min(x,y) for x,y in zip(beta[1:],sigma))-sum(sigma)

def fill(beta,sigma,m):
    g=list(sigma)
    for j,x in enumerate(beta):
        cap=x if not j else min(x,sigma[j-1])
        t=min(m,cap-g[j])
        assert t>=0
        m-=t
        g[j]+=t
    assert not m
    return tuple(g)

def exhaustive(k,M):
    count=strips=distinct=0
    box=shapes(k,M)
    for beta in box:
        inside=[p for p in box if all(x<=y for x,y in zip(p,beta))]
        for sig in inside:
            count+=1
            skew(beta,sig)
            # Enumerate directly by never adding two boxes in one column.
            possible={}
            for p in inside:
                if any(x<y for x,y in zip(p,sig)):continue
                cols=[j for x,y in zip(p,sig) for j in range(y,x)]
                if len(cols)!=len(set(cols)):continue
                possible.setdefault(len(cols),set()).add(p)
                strips+=1
            assert set(possible)==set(range(capacity(beta,sig)+1))
            for m,options in possible.items():
                g=fill(beta,sig,m)
                assert g in options
                if sig[0]<=beta[1]:
                    assert min(g[0],beta[1])-g[1]>=min(sig[0]-sig[1],beta[1]-sig[0])
                distinct+=1
    return count,strips,distinct

def inserted(k):
    rng=Random(710+k)
    first=last=middle=0
    for _ in range(1000):
        beta=tuple(sorted((rng.randrange(500,2001) for _ in range(k)),reverse=True))
        w=sorted([rng.randrange(x-100) for x in beta[1:]],reverse=True)
        z=rng.randrange(beta[1]-100)
        p=sorted(w+[z],reverse=True)
        first+=int(p.index(z)==0)
        last+=int(p.index(z)==k-1)
        middle+=int(p.index(z) not in [0,k-1])
        D=5
        rho=sorted((max(0,x+rng.randrange(-D,D+1)) for x in p),reverse=True)
        assert all(abs(x-y)<=D for x,y in zip(p,rho))
        parts=[0]*k
        for _ in range(21):parts[rng.randrange(k)]+=1
        theta=sorted(parts,reverse=True)
        theta[0]+=13
        r=rng.randrange(20)
        sigma=tuple(x+y+2*r*(j==0) for j,(x,y) in enumerate(zip(rho,theta)))
        assert sigma[0]<=beta[1] and all(x<=y for x,y in zip(sigma,beta))
        L=capacity(beta,sigma)
        assert L>=beta[0]-z-2*k*D-sum(theta)
        for m in (0,L,rng.randrange(L+1)):
            g=fill(beta,sigma,m)
            assert min(g[0],beta[1])-g[1]>=min(13,beta[1]-sigma[0])
    assert first and last and (k==2 or middle)
    return first,middle,last

if __name__=='__main__':
    print('rank planes nonidentity-permutations centered-traces')
    for k in range(2,8):print(k,*separator(k),flush=True)
    print('rank width skew-fillings strips possible-sizes')
    for k,M in [(2,10),(3,6),(4,5),(5,3)]:
        print(k,M,*exhaustive(k,M),flush=True)
    print('rank insertions-first interior last')
    for k in [2,3,4,5,8,12,24,64]:print(k,*inserted(k),flush=True)
