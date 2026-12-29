"""Finite checks of weight, projection, and tangent conditions in Lemma 2.
No orbit extension or degree threshold is inferred from these tests.
"""
from itertools import product

def mons(d, n=4):
    if n==1:
        yield (d,)
    else:
        for i in range(d+1):
            for v in mons(d-i,n-1):
                yield (i,)+v

def move(v,i,j):
    assert i != j and v[i]
    return tuple(x-(t==i)+(t==j) for t,x in enumerate(v))

def no_zero_subset(ws):
    sums=set()
    for w in ws:
        sums |= {w+s for s in (sums|{0})}
        assert 0 not in sums

def projects(lines, u, receiver=None):
    return {j for j in range(lines)
            if u[j] == 3 and (receiver is None or receiver[j] == 1)}

# Simultaneous weights for common lines at a minimum.  The chosen
# complement meets no obligatory tangent on the protected list, tested
# here on monomial inputs with each common factor present exactly once.
ngrade=nline=0
for p in (1,2):
    for l in range(1,p+2):
        protected=[v for v in mons(p+1) if v[:l]==(1,)*l]
        assert protected
        for i,j in product(range(4),repeat=2):
            if i==j:
                continue
            wt=tuple((t==j)-(t==i) for t in range(l))
            assert max(wt)<=1
            if i<l:
                for v in protected:
                    assert v[i]==1
                    w=move(v,i,j)
                    assert tuple(t-1 for t in w[:l])==wt
                    ngrade+=1
            if i>=l and j<l:
                # A jointly spanning marked list contains a component
                # with this residual direction. Test the weight effect.
                for r in range(p,8):
                    for v in mons(r+1):
                        if v[:l]!=(1,)*l or not v[i]:
                            continue
                        w=move(v,i,j)
                        assert tuple(t-1 for t in w[:l])==wt
                        nline+=1
print('Negative tangent tests',ngrade,'positive tangent tests',nline)

count=negative=positive=0
for d in range(2,41):
    for m in range(d):
        no_zero_subset([d]+[-1]*m)
        no_zero_subset([-1]*m)
        count+=1
    full=(d+1,0,0,0)
    for u in mons(3):
        if u[0] in (0,1):
            for l in range(1,5):
                assert not projects(l,u,full)
                if u[0]==1 and d>=3:
                    for j in range(1,4):
                        assert not projects(l,move(u,0,j),full)
                        w=move(full,0,j)
                        assert w[0]-1>=2
                        assert not projects(l,u,w)
                        negative+=1
for u in mons(3):
    if u[0]!=1:
        continue
    for l in range(1,5):
        assert not projects(l,u)
        for j in range(1,4):
            if u[j]:
                assert not projects(l,move(u,j,0))
                positive+=1
for ws in ([1],[1,1]):
    no_zero_subset(ws)
print('Main derivative profiles',count)
print('Negative corrections',negative,'positive corrections',positive)
# Necessity of the two restrictions used in the proof.
assert move((2,0,1,0),2,0)==(3,0,0,0)
assert sum([5]+[-1]*5)==0
print('The second positive tangent can reach the full cubic.')
print('At m=d the derivative weights admit a zero sum.')
