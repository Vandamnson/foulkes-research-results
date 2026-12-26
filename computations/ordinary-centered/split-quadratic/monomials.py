"""Project the torus words directly, without the reductions in the proof."""
from pathlib import Path
from runpy import run_path
base = Path(__file__).resolve().parents[1]
diag = run_path(str(base / 'one-deficit' / 'projection.py'))['diagonal']


def ascending(n, amount, lo=0):
    if n==0:
        if amount==0: yield ()
        return
    for x in range(lo, amount//n+1):
        for z in ascending(n-1,amount-x,x): yield (x,)+z


def profiles(a,N):
    small, big = divmod(a,N)
    for v in range(a+1):
        for u in ascending(big,v):
            for w in ascending(N-big,a-v):
                yield tuple((small+1,x) for x in u)+tuple((small,x) for x in w)


def check(a, first, last):
    total=balanced=over=0
    for N in range(first,last+1):
        for cols in profiles(a,N):
            bad = max(d+h for d,h in cols)>a
            neutral = all(d==h for d,h in cols)
            val = diag(cols,a)
            assert val>=0 and (val==0)==(bad or neutral), (a,N,cols,val)
            total+=1
            balanced+=neutral
            over+=bad
    print('a',a,'N',first,'to',last,'profiles',total,'equal',balanced,'oversize',over)


def merges():
    # Check the local reduction claim directly on unordered small lists.
    from itertools import combinations_with_replacement
    coeff = run_path(str(base / 'one-deficit' / 'coupling.py'))['coefficient']
    pairs=[(d,h) for d in range(4) for h in range(4) if d+h]
    def mixed(cols):
        d,h=cols[0]
        return any(d*g!=h*e for e,g in cols)
    count=0
    for q in range(4,7):
        for cols in combinations_with_replacement(pairs,q):
            if not mixed(cols) or min(map(sum,zip(*cols)))<2: continue
            if all(d+h==1 for d,h in cols): continue
            for i,(d,h) in enumerate(cols):
                for j,(e,g) in enumerate(cols[:i]):
                    for step in (1,2):
                        if not coeff(d,h,e,g,step): continue
                        out=(d+e-step,h+g-step)
                        rest=cols[:j]+cols[j+1:i]+cols[i+1:]+((out,) if sum(out) else ())
                        if len(rest)>=q-step and mixed(rest): break
                    else: continue
                    break
                else: continue
                break
            else: raise AssertionError(cols)
            count+=1
    print('local reductions',count)


if __name__=='__main__':
    for a in (11,13,15,17):
        check(a,(a+1)//2,a)
        if a>=13: check(a,6,(a-1)//2)
    merges()
