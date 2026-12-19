"""Check the manuscript totals and cross-link the independent transcripts."""
from pathlib import Path
from ast import literal_eval

folder=Path(__file__).resolve().parent

def rows(name):
    return (folder/(name+'.txt')).read_text().splitlines()

def ints(name):
    return [tuple(map(int,r.split())) for r in rows(name) if r and r[0].isdigit()]

paper=(folder/'Comparison.md').read_text()
table=[tuple(map(int,r.strip('|').replace(',','').split('|'))) for r in paper.splitlines()
       if r.startswith('| ') and r[2].isdigit()]
finite=ints('finite')
assert len(finite)==len(table)==7
for row,(a,t,n,e,s,k,u,v) in zip(table,finite):
    assert row==(a,t,n,e,s)
    assert e+s==n and v>=u>=0
print('small tails comparisons equal strict',*list(map(sum,zip(*table)))[1:])
steps=ints('comparison')
assert len(steps)==6
for (a,h,j,n,*_),f in zip(steps[:3],finite[-3:]):
    assert (a,h,j,n)==(f[0],f[0],2*f[0]-2,f[2])
print('increments cost demand flat',*list(map(sum,zip(*steps)))[3:7])
for r in rows('allocation')[-2:]:
    a,b,rest=r.split(' ',2)
    shape,_,values=rest.partition(') ')
    shape=literal_eval(shape+')')
    a,b=int(a),int(b)
    S,T,K,C,charge=map(int,values.split())
    assert sum(shape)==a*b and sum(shape[1:])==3*a-1 and b==a+1
    assert T-S==K-C>0 and charge>0 and shape[1:]==(a+2,a-1,a-2)
    if a==9:
        assert str(shape).replace(' ','') in paper
        for val in (S,T,K,C):assert f'{val:,}'.replace(',','{,}') in paper
    print('example',a,b,shape,S,T,T-S)
assert rows('extended')[:len(rows('full_ideal'))]==rows('full_ideal')
assert len(ints('extended'))==6
for p,y,n,d,ideal,higher,cost,gain,witness in ints('extended'):
    assert d>=ideal+higher+gain and cost==gain and witness==1
print('orbit tests',len(ints('extended')))
print('graphs total requiring-reduction',*list(map(sum,zip(*ints('graphs'))))[2:4])
print('apolar ambient kernel products span',*list(map(sum,zip(*ints('apolar'))))[2:])
for t in ('derivative','double'):
    b=[tuple(map(int,r.split()[4:])) for r in rows('rank') if r.startswith(t)]
    assert all(d-k==s for c,d,k,s in b)
    print(t,'weights columns source kernel rank',len(b),*map(sum,zip(*b)))
