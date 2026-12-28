"""Test the one-letter specialization via the alternant for Schur functors."""
from itertools import permutations
from collections import Counter
from residue import quotient, predict, schur

def times(a,b):
    out=Counter()
    for j,v in a.items():
        for k,w in b.items():
            out[j+k]+=v*w
    return out

def alternant(mu):
    out=Counter()
    for seq in permutations(range(4)):
        wt=sum((3-2*j)*(3-i+mu[i]) for i,j in enumerate(seq))
        out[wt]+=(-1)**sum(seq[i]>seq[j] for i in range(4) for j in range(i+1,4))
    return out

den=alternant((0,)*4)
checks=0
for v in range(1,41):
    a=quotient((v,))
    assert all(-v<k<=0 for k,z in a)
    for j in range(v):
        y={z:w for (k,z),w in a.items() if k==-j}
        mu=(j+1,)+(1,)*(v-1-j)
        assert times(y,den)==(alternant(mu+(0,)*(4-len(mu))) if len(mu)<=4 else Counter())
        checks+=1
print("hook alternants",checks)
checks=0
for f in range(1,9):
    for v in range(1,7):
        mu=(f+v+1,v+1,v)
        a=schur(1,mu)
        assert predict(mu)==a
        for s in {s for s,z in a}:
            y={z:h for (t,z),h in a.items() if t==s}
            prod=times(y,{-2:1,2:1})
            assert all(prod[z]>=prod[z+2] for z in range(max(prod)+1))
            checks+=1
print("nonnegative products at twist one",checks)
