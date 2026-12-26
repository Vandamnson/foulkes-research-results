"""Project the two first-variation vectors directly at the smallest two dimensions."""
from torus import first, base
from runpy import run_path
from itertools import permutations
checks=run_path(str(base/'bounded-exceptions'/'variation.py'))


def verify(a,N):
    choices=set()
    d=first(a,N)
    for i,j in permutations(range(N),2):
        x,y=d[i],d[j]
        choices.add((x,y)+tuple(v for k,v in enumerate(d) if k not in (i,j)))
    count=ind=full=0
    for ds in sorted(choices):
        for t in range(1,ds[0]):
            for v in checks['words'](N-1,t):
                rank,support=checks['test'](ds,v)
                count+=1
                ind+=rank
                full+=support
    print('a N',a,N,'tested',count,'independent',ind,'full support',full)


if __name__=='__main__':
    for a in (24,25,26,29,30,31,34):verify(a,5)
    for a in (25,30):verify(a,6)
