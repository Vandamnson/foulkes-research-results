"""Repeat the finite induction at a second prime, checking the dimensions by Pieri."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import evaluation as ev
import pivots as pv
import bases
import quotient as quo
from increments import schur,strips,sites
from direct import atoms
from math import isqrt

def verify_high(cols):
    word=cols[0]
    mu=tuple(map(sum,zip(*word)))
    n=sum(word[0])
    m=n+1
    l=m//2
    high=old_null(cols)
    # Independently count the highest multiplicity. The even longest
    # profile has only pairs, the odd one has a cubic and pairs.
    vals=0
    for beta in strips(mu,n):
        if mode=='pivot':
            for gamma in strips(beta,3*(m%2)):
                vals+=schur(gamma,l-m%2,2,2)
        else:
            vals+=sum(schur(beta,k,2,m) for k in range(1,l+1-int(mode=='omit')))
    assert len(high)==vals,(n,mu,mode,len(high),vals)
    counts.append((len(cols),vals))
    return high

def verify_pivot(n,lam):
    ans=old_basis(n,lam)
    # Count the whole weight by separating the optional cubic, donor
    # and product of quadratics. sites() uses a Newton recurrence.
    r=n+1
    val=0
    for c in atoms(lam,3*(r%2)):
        if sum(c)!=3*(r%2):continue
        rest=pv.subtract(lam,c)
        t=r//2-r%2
        for u in atoms(rest,2*t):
            if sum(u)==2*t:
                val+=sites(tuple(sorted(filter(None,u),reverse=True)),t,2,2)
    assert len(ans)==val,(n,lam,len(ans),val)
    return ans

if __name__=='__main__':
    # All modules using the field, including the row elimination routine,
    # must agree. Vary the sample points as well as the characteristic.
    p=65537
    assert all(p%j for j in range(2,isqrt(p)+1))
    ev.P=pv.P=bases.P=quo.P=p
    getrows=ev.values
    def samples(n,w,c,seed,p):return getrows(n,w,c,seed+43,p)
    ev.values=pv.values=bases.values=samples
    old_null=pv.nullspace
    old_basis=pv.pivot_basis
    bases.nullspace=pv.nullspace=verify_high
    pv.pivot_basis=verify_pivot
    print('prime',p)
    for n in (4,5,6):ev.check(n,0)
    for mode in ('full','omit','pivot'):
        counts=[]
        with redirect_stdout(StringIO()) as out:
            if mode=='pivot':
                for n in range(7,17):pv.test(n)
            else:
                for n in (5,6):bases.check(n,mode=='omit')
        # Compare every resulting rank and surviving label.
        reference='pivots' if mode=='pivot' else 'bases'
        text=Path(__file__).with_name(reference+'.txt').read_text()
        lines=text.splitlines()[2:]
        if mode!='pivot':
            j=2*int(mode=='omit')
            lines=lines[j:j+2]+lines[j+4:j+6]
        assert lines==out.getvalue().splitlines()
        print(mode,'nonempty weights, columns, highest',len(counts),
              *(sum(col) for col in zip(*counts)),flush=True)
