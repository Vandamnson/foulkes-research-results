"""Finite ordinary checks beyond the previous threshold."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base/"binary-incidence"))
from two_sites import actual
assert __debug__


def scores(nu):
    q,L = nu[0],len(nu)+2
    return [(L-d)**2-2*sum(max(0,x-d) for x in (q,q)+nu) for d in range(q+1)]


def main():
    print("L prefix_before_twos a b B minimizers profile S T difference source_cap_loss target_cap_loss")
    for L,prefix,H,gap in [(12,(6,3),1,1),(15,(8,)*7,1,1),(16,(8,)*8,1,2),
                           (16,(9,4,3),1,2),(17,(10,4),2,1),(18,(10,5),2,2),
                           (18,(11,4),1,1),(20,(12,10,4),1,1),
                           (21,(13,4),1,2),(16,(8,4),8,1)]:
        a,b = L+H,L+H+gap
        nu = prefix+(2,)*(L-2-len(prefix))
        q = nu[0]
        F = scores(nu)
        B = min(F)//2
        assert B>=q and L<=2*q and B>b
        assert B+sum(nu[:2])<3*(a+1)
        S = actual(a,b,(B,)+nu)
        T = actual(b,a,(B,)+nu)
        assert 0<S[-1]<=T[-1] and S[0]>S[-1] and T[0]>T[-1]
        arg = tuple(i for i,x in enumerate(F) if x==min(F))
        print(L,prefix,a,b,B,arg,min(F),S[-1],T[-1],T[-1]-S[-1],S[0]-S[-1],T[0]-T[-1],flush=True)


if __name__=="__main__":
    main()
