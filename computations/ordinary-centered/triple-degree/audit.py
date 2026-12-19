"""Verify the example, the missed class, and all reported totals."""
from pathlib import Path
from math import prod
from small import M,test
from last_block import P,columns,row
from random import Random
from direct import det
from demand import targets
here=Path(__file__).resolve().parent

def data(name,key=None):
    for line in (here/(name+'.txt')).read_text().splitlines():
        a=line.split()
        if key is not None:
            if a[0]!=key:continue
            a=a[1:]
        if all(i.isnumeric() for i in a):yield tuple(map(int,a))

def witness(p):
    sites=[(1,0)]*(p-3)+[(0,1)]*2+[(3-p,-2)]
    assert not any(map(sum,zip(*sites)))
    value=sum(prod(u*y-x*v for j,(u,v) in enumerate(sites) if i!=j)
              for i,(x,y) in enumerate(sites))
    assert value==(-2)**(p-3)*(p-3)**2!=0

def report(name,nums):
    print(name,*map(sum,zip(*nums)))

if __name__=='__main__':
    mu=(11,8,8)
    a=9
    vals=(M(9,9,mu),M(9,10,mu),M(10,9,mu),*test(a,0,mu))
    assert vals==(7519,7727,12369,4850,208)
    print('worked example',mu,*vals)
    for p in range(5,81):witness(p)
    print('rectangular witness p=5..80')
    for prime,seed,n,k,value in data('last_block'):
        rng=Random(seed)
        cols=list(columns())
        assert prime==P and n==k==len(cols)==42
        assert det([row(rng,cols) for i in cols])%prime==value!=0
        print('integer determinant reduced mod',P,'seed',seed,value)
    for p,later,size,count,maxval in data('reserve'):
        z=targets(p,bool(later))
        assert (len(z),sum(z.values()),max(z.values()))==(size,count,maxval)
    for p,y,cols,ideal,z,gain,loss in data('partial'):
        assert 0<gain<=z and z-gain==loss==int(y==p-1)
    for key in ('derivative','double'):
        rows=list(data('ranks',key))
        for n,t,y,c,dim,k,r in rows:assert dim-k==r
        report(key+' dimension kernel rank',(r[-3:] for r in rows))
    report('ordinary legal equal strict',(r[1:] for r in data('small','ordinary')))
    inc=list(data('small','all'))+list(data('small','later'))
    report('increments count equal outer inner',(r[-4:] for r in inc))
    report('reserves shapes charges',(r[2:4] for r in data('reserve')))
    report('first whole tested nonzero',(r[1:3] for r in data('first','whole')))
    report('first loss shapes charges',(r[1:3] for r in data('first','loss')))
    alloc=tuple(map(sum,zip(*(r[1:] for r in data('allocation')))))
    assert [alloc]==list(data('allocation','total'))
    print('allocations',*alloc)
    print('intersections',len(list(data('intersections'))))
