"""Exact tests of positivity for partitions whose third and later parts are even."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
from finite import centered,ordinary,cyclic,weight
from direct import det

def witness(j,a):
    # Independent columns through the origin in the sum-zero hyperplane
    # on j+2 rows. They span the orthocomplement of (1,...,1) and e1-e2.
    rows=[tuple(int(i<2) - 2*int(i==2+h) for h in range(j))
          for i in range(a)]
    assert all(sum(col)==0 for col in zip(*rows))
    squares={S:det([rows[i] for i in S])**2 for S in combinations(range(j+2),j)}
    total=sum(squares.values())
    diag=[sum(x for S,x in squares.items() if i in S) for i in range(a)]
    value=sum(v[0]*d for v,d in zip(rows,diag))
    assert total and value==-total
    return value

def criterion(a,b,mu):
    assert len(mu)<=a-1 and mu[0]>=2 and not any(x%2 for x in mu[1:])
    m=mu+(0,)*(a-len(mu))
    r=0
    if m[0]%2:
        r=3
        j=1
        if m[0]-m[1]==1:
            j=2
            while j<a-1 and m[j]==m[1]:j+=1
            if j==a-1:
                assert m[:-1]==(m[1]+1,)+(m[1],)*(a-2)
                return 'exception'
        m=tuple(x-(3 if i==0 else 2 if i<j else 0) for i,x in enumerate(m))
    assert min(m)>=0 and all(x>=y for x,y in zip(m,m[1:])) and not any(x%2 for x in m)
    need=r+2*((sum(m)+m[0]+2*a-1)//(2*a))
    if need<=b:
        if any(m):
            assert r+cyclic(a,b-r,tuple(x for x in m if x))==need
        return 'odd' if r else 'even'
    return 'uncertified'

def cases(a,b,top):
    tally=Counter()
    for t in combinations_with_replacement(range(0,top+1,2),a-2):
        for x in range(max(2,t[-1]),top+1):
            mu=(x,)+tuple(y for y in t[::-1] if y)
            first=a*b-sum(mu)
            if first<x:continue
            kind=criterion(a,b,mu)
            z=centered(a,mu)
            assert (z==0)==(kind=='exception')
            S=ordinary(a,b,(first,)+mu)
            assert S<=z
            if kind=='exception':assert S==0
            if kind in ('even','odd'):assert S>0
            if first-x>=4*a or x<=b:assert (S==0)==(kind=='exception')
            tally[kind]+=1
            tally['cap']+=(x>b and kind in ('even','odd'))
            tally['uncertified_positive']+=(kind=='uncertified' and S>0)
    weight.cache_clear()
    return [tally[key] for key in ('even','odd','exception','uncertified','uncertified_positive','cap')]

if __name__=='__main__':
    print('a witnesses minimum-absolute-value vanishing-last-shape')
    for a in range(3,13):
        vals=[]
        for j in range(1,a-1):
            vals.append(abs(witness(j,a)))
            assert centered(a,(3,)+(2,)*(j-1))==1
        assert centered(a,(3,)+(2,)*(a-2))==0
        print(a,len(vals),min(vals),1,flush=True)
    print('a b top certified-even certified-odd exception uncovered uncovered-positive certified-above-cap')
    for args in [(3,6,9),(4,5,9),(4,8,10),(5,6,8),(5,7,8),(6,7,6)]:
        print(*args,*cases(*args),flush=True)
