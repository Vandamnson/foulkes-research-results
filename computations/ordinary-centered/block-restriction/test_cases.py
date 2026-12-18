"""Ordinary Schur multiplicities independently of the block argument."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scalar-channel'))
from direct import ordinary,weight

examples=[
 (2,11,(12,8,2,2,2)),
 (2,11,(13,9,2,1,1)),
 (3,13,(14,12,2,1,1,1)),
 (2,18,(19,14,7)),
 (2,18,(20,13,6,1)),
 (3,15,(16,8,8,3)),
 (3,23,(24,20,7)),
]
def hypotheses(s,a,mu):
    u=sum(mu[2:])
    ell=len(mu)+1
    assert all(x>=y for x,y in zip(mu,mu[1:]))
    assert sum(mu)==2*a+2+s
    tests=(a>=2*s+7 and ell>s+3,
           a>=3*s+6 and u>5*s//2+3,
           a>=11*s//2+7 and u>2*s)
    assert any(tests)
    return tests

def check(s,a,mu):
    tests=hypotheses(s,a,mu)
    def M(j,c):
        return ordinary(j,c,(j*c-sum(mu),)+mu)
    x=M(a,a+1)
    y=M(a+1,a)
    assert y>=x
    weight.cache_clear()
    return ' '.join(map(str,(s,a,mu,tuple(k+1 for k,v in enumerate(tests) if v),x,y,y-x)))

def run(line):return check(*line)
if __name__=='__main__':
    for line in examples:hypotheses(*line)
    print('s a tail tests S T gap')
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=2) as pool:
        for line in pool.map(run,examples):print(line,flush=True)
