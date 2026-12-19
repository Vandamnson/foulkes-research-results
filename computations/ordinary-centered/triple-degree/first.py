"""Check the positive h_n terms for the first later increment at moderate sizes."""
from pathlib import Path
import sys
from functools import cache
from demand import targets,down
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'cap-separation'))
from steps import centered,partitions,skew,strips

@cache
def Z(m,mu):
    e=sum(mu)-m
    assert 0<=e<=m-1
    val= (centered(m,mu)-centered(m-1,mu)
          -sum(centered(e,u) for u in strips(mu,m)))
    assert val>=0
    return val

def actual(p,nu):
    return Z(p,nu)+Z(p-1,nu)

def original(p):
    # The charge at q=p misses only this particular summand.
    base=min(actual(p,t) for t in down((p-1,p-2)))
    assert base>=1
    tested=nonzero=0
    for x in range(1,p-2):
        for y in range(min(x,p-3-x)+1):
            for tail in partitions(p-3-x-y,p,p-3):
                mu=(p+x,p+y)+tail
                need=skew(mu,(p,p))
                tested+=1
                if not need:continue
                nonzero+=1
                cap=0
                for nu in strips(mu,p+1):
                    cap+=actual(p,nu)
                    if cap>=need:break
                assert cap>=need,(p,mu,cap,need)
    print('whole',p,tested,nonzero,base,flush=True)

def remainder(p):
    demands=targets(p,True)
    margins=[actual(p,t)-n for t,n in demands.items()]
    assert min(margins)>=0
    print('loss',p,len(demands),sum(demands.values()),min(margins),flush=True)

if __name__=='__main__':
    print('whole p diagrams nonzero available-on-predecessors')
    for p in range(12,18):original(p)
    print('loss p shapes charges least-surplus')
    for p in range(18,24):remainder(p)
