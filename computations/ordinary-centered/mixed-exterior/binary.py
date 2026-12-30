"""Direct checks of the normalized exterior map in Rank.md.

Compute sparse ranks over the field of two elements. The examples use small
explicit systematic codes with the same distance condition and smaller
dimensions than the general sufficient estimates. Standard library only.
"""
from itertools import combinations, product
from math import comb
from random import Random

assert __debug__


def mask(indices):
    return sum(1<<i for i in indices)


def xorwords(seq):
    ans=0
    for m in seq: ans^=m
    return ans


def polynomial_sum(terms):
    ans=set()
    for x in terms:
        if x in ans: ans.remove(x)
        else: ans.add(x)
    return ans


def expand_E(c,blocks):
    terms=[0]
    for i,b in enumerate(blocks):
        if c>>i&1:
            terms+= [x|b for x in terms]
    return terms


def multiply(left,right):
    return polynomial_sum(x|y for x in left for y in right if not x&y)


def wedge_divided(P,w):
    """Compute exterior divided powers directly, prior to reduction."""
    def disjoint_product(term):
        value=0
        for a in term:
            if value&a:return -1
            value|=a
        return value
    terms=(disjoint_product(t) for t in combinations(P,w))
    return polynomial_sum(x for x in terms if x>=0)


def systematic(K,H):
    if H==1:
        return K+1,[(1<<i)|(1<<K) for i in range(K)]
    assert H==2
    parity=2
    while 2**parity-parity-1<K:
        parity+=1
    extras=[j for j in range(1,1<<parity) if j.bit_count()>=2]
    return K+parity,[(1<<i)|(extras[i]<<K) for i in range(K)]


def all_ij(groups,W):
    for i in range(W+1):
        for j in range(W+1 if groups==2 else 1):
            if 1<=i+j<=W:
                yield i,j


def code_example(groups,H,W,extra):
    T=H+W+extra
    N=H+W
    K=groups*T
    L,codes=systematic(K,H)
    for S in range(1,1<<K):
        assert xorwords(c for i,c in enumerate(codes) if S>>i&1).bit_count()>H
    r=2*groups
    private=[]
    offset=0
    for i in range(K):
        width=1 if i<T else 3
        private.append(mask(range(offset,offset+width)))
        offset+=width
    codeblocks=[mask(range(offset+r*k,offset+r*(k+1))) for k in range(L)]
    offset+=r*L
    residual=list(range(offset,offset+N))
    E=offset+N+1
    rng=Random(groups*10000+H*1000+W*100+extra)
    cols=[]
    for i in range(groups):
        inds=rng.sample(residual,N)
        # A triangular full-rank matrix with a possible duplicate column.
        groupcols=[{1<<x for x in [v]+[w for w in inds[:j] if rng.randrange(2)]}
                   for j,v in enumerate(inds)]
        cols+=groupcols+[groupcols[-1]]*extra
    tags=[{private[i]|a for a in col} for i,col in enumerate(cols)]
    vals=[expand_E(c,codeblocks) for c in codes]
    forms=[polynomial_sum(x for i in range(k*T,(k+1)*T)
                          for x in multiply(tags[i],vals[i])) for k in range(groups)]
    for i,f in enumerate(forms):
        assert all(x.bit_count()%r==2*(i+1)%r for x in f)
    divided={}
    for i,j in all_ij(groups,W):
        actual=wedge_divided(forms[0],i)
        if j:
            actual=multiply(actual,wedge_divided(forms[1],j))
        expected=set()
        for left in combinations(range(T),i):
            for right in combinations(range(T,K),j):
                subset=left+right
                term={0}
                for z in subset:
                    term=multiply(term,tags[z])
                c=xorwords(codes[z] for z in subset)
                expected^=multiply(term,expand_E(c,codeblocks))
        assert actual==expected
        divided[i,j]=actual


    D=H+r*W+r*L
    def pivot_rank():
        basis={}
        for deg in range(H+1):
            for I in combinations(range(E),deg):
                z=mask(I)
                for (i,j),poly in divided.items():
                    col={a|z for a in poly if not a&z and H<(a|z).bit_count()<=D}
                    while col:
                        pivot=max(col)
                        if pivot in basis:
                            col^=basis[pivot]
                        else:
                            basis[pivot]=col
                            break
                    assert col, (groups,H,W,extra,i,j,I)
        return len(basis)
    actual=pivot_rank()
    assert actual==sum(comb(E,k) for k in range(H+1))*len(divided)
    print("forms,H,W,T,code length,ambient dimension,rank",
          groups,H,W,T,L,E,actual,flush=True)
    return actual


def dimensions():
    rng=Random(20261230)
    for _ in range(10000):
        H=rng.randint(1,1000)
        W=rng.randint(1,500)
        a=rng.randint(3,10**8)
        t=rng.choice((8,16,31,32))
        T=H+W+t
        N=H+W+(a+2+t)//(t+1)
        assert (N-H-W+1)*(T-H-W+1)>a+1
        for groups in (1,2):
            K=groups*T
            L=2*K+3*H
            F=(1 if groups==1 else 4)*T+2*groups*L+N
            D=H+2*groups*(W+L)
            assert D<=F
            assert F==((12*H+6*W+5*t) if groups==1 else (33*H+21*W+20*t))+(a+t+2)//(t+1)
    print("Numerical settings",20000)


if __name__=='__main__':
    dimensions()
    total=0
    for example in ((1,1,2,0),(1,2,2,1),(2,1,2,0),(2,1,3,1),(2,2,2,0)):
        total+=code_example(*example)
    print("Total matrix columns",total)
