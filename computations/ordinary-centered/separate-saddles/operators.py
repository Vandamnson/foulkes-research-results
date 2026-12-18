"""Check simultaneous spectral minima and transfers on small tensor spaces."""
from collections import defaultdict
from itertools import permutations,product
from math import prod
from functools import cache
import numpy as np
assert __debug__

GRID=[(.90,.85,1.00),(.73,.68,1.003),(.60,.49,1.015),(.52,.4,1.07)]


@cache
def power(d,l,x,y):
    return sum(x**(l*i)*y**(l*j) for i in range(d+1) for j in range(d-i+1))


def op(K,words,skip,d):
    # On the tensor weight space choose the full or reduced stabilizer.
    index={w:i for i,w in enumerate(words)}
    result=np.zeros((len(GRID),len(words),len(words)))
    for p in permutations(range(len(K))):
        if any(p[i]!=i for i in skip) or any(K[i]!=K[j] for i,j in enumerate(p)):
            continue
        seen=set()
        coeff=np.ones(len(GRID))
        for i,k in enumerate(K):
            if i in seen: continue
            j=i
            count=0
            while j not in seen:
                seen.add(j)
                count+=1
                j=p[j]
            if count>1:
                coeff*=np.array([power(d-k,count,x,y)/power(d-k,1,x,y)**count
                                 for x,y,_ in GRID])
        for i,w in enumerate(words):
            j=index[tuple(p[b] for b in w)]
            result[:,j,i]+=coeff
    for M,(_,_,scale) in zip(result,GRID):
        M*=scale
        assert np.allclose(M,M.T,atol=1e-12)
    return result


def minimize(matrices):
    # Degeneracies are allowed. Check the resulting basis for all matrices.
    eig,U=np.linalg.eigh(sum(z*M for z,M in zip([1.,2**.5,3**.5,5**.5],matrices)))
    assert eig.min()>0
    levels=[]
    for M in matrices:
        L=U.T@M@U
        levels.append(np.diag(L))
        assert np.max(abs(L-np.diag(np.diag(L))))<1e-10
    levels=np.array(levels)
    assert levels.min()>0
    W=(U*levels.min(axis=0))@U.T
    return W,set(levels.argmin(axis=0).tolist())


def test(N,m,d):
    data=defaultdict(list)
    for w in product(range(N),repeat=m):
        data[tuple(w.count(i) for i in range(N))].append(w)
    full,reduced={},{}
    optimizers=set()
    for K,words in data.items():
        full[K],opt=minimize(op(K,words,[],d))
        optimizers.update(opt)
        reduced[K],_=minimize(op(K,words,[0,1],d))
        assert np.max(abs(full[K]@reduced[K]-reduced[K]@full[K]))<1e-10
        for A,B in [(reduced[K],full[K]),(full[K],reduced[K])]:
            assert np.linalg.eigvalsh(3*B-A).min()>0
    def transfer(K,i,j):
        if K[j]==0: return None,None
        dest=list(K)
        dest[i]+=1
        dest[j]-=1
        dest=tuple(dest)
        index={w:b for b,w in enumerate(data[dest])}
        E=np.zeros((len(index),len(data[K])))
        for a,w in enumerate(data[K]):
            for b,c in enumerate(w):
                if c==j: E[index[w[:b]+(i,)+w[b+1:]],a]+=1
        return dest,E
    def square(K,i,j):
        # D_{ij} = sum E_{p i} E_{j p}. D_{01} goes down the 01 string.
        ans=0
        for p in range(N):
            dest,V=transfer(K,j,p)
            if dest is None: continue
            k2,U=transfer(dest,p,i)
            if U is not None: ans=ans+U@V
        return ans
    def tilt(K):
        return np.exp(.1*sum((N+(z-m/N)**2)**.5 for z in K[:1]))
    lhs=rhs=0.
    count=changed=0
    for K,words in data.items():
        if K[1]==0: continue
        K2=(K[0]+1,K[1]-1)+K[2:]
        index={w:i for i,w in enumerate(data[K2])}
        E=np.zeros((len(index),len(words)))
        for i,w in enumerate(words):
            for j,b in enumerate(w):
                if b==1: E[index[w[:j]+(0,)+w[j+1:]],i]+=1
        assert np.max(abs(E@reduced[K]-reduced[K2]@E))<1e-10
        D=square(K2,0,1)
        assert D.shape==E.T.shape
        assert np.max(abs(D@reduced[K2]-reduced[K]@D))<1e-10
        lhs+=tilt(K2)*np.trace(reduced[K2]@E@D)-tilt(K)*np.trace(reduced[K]@D@E)
        rhs+=(tilt(K2)-tilt(K))*np.trace(reduced[K2]@E@D)
        changed+=int(np.max(abs(E@full[K]-full[K2]@E))>1e-7)
        count+=1
    assert abs(lhs-rhs)<1e-9 and abs(rhs)>1e-6
    print('N=%d m=%d d=%d   weights %d   transfer blocks %d   changed %d   grid minima %s'%
          (N,m,d,len(data),count,changed,sorted(optimizers)))
    assert changed and len(optimizers)>=2


if __name__=='__main__':
    for args in [(4,3,7),(4,4,8),(5,3,7),(5,4,9)]: test(*args)
