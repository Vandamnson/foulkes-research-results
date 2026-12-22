"""Local rank of (E_uy A, E_ux A) before imposing further symmetries."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plane-transfer'))
from ranks import powers,subtract,rank,prime
from identities import transfer,add
assert __debug__

def check(d):
    # Fix a weight containing both three-slot types.
    wt=(d,d-1,d-1)
    both=[]
    extra=[]
    for u in powers(3,d-1):
        for x in powers(3,d):
            y=subtract(subtract(wt,u),x)
            if min(y)<0:continue
            W={(u,x,y):1}
            A=transfer(W,0,1)
            C=add(transfer(A,0,2),transfer(A,0,1))
            # The two blocks are in distinct degrees. The new one is too.
            both.append(C)
            extra.append(add(C,transfer(W,1,2)))
    null=len(both)-rank(both)
    rest=len(extra)-rank(extra)
    print('d',d,'columns',len(both),'null mod',prime,null,'after shear condition',rest,flush=True)
    assert null==rest==2

if __name__=='__main__':
    for d in range(2,15):
        check(d)
