"""Finite shape inequalities in the deduction. No asymptotic onset is used."""
from collections import Counter
from pathlib import Path
from math import isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts
assert __debug__


def main():
    C = Counter()
    for p in range(1,24):
        for nu in parts(p):
            q,L = nu[0],len(nu)+2
            cols = tuple(sum(x>=j for x in nu) for j in range(1,q+1))
            assert sum(cols)==p
            C["tails"] += 1
            for B in sorted({q,q*q,max(q,L*L//8),max(q,L*(L+1)//2)}):
                H = max(q,isqrt(2*B-1)+1)
                for l in (0,1,2,4):
                    U = sum(nu[l:l+H])
                    assert H*sum(nu[l:])<=max(H,len(nu)-l)*U
                    C["initial means"] += 1
                u0,u1 = sum(nu[:H]),sum(nu[1:1+H])
                for d in range(1,q+3):
                    td = sum(max(0,x-d) for x in nu)
                    assert td==sum(cols[d:]) and q<=d+td
                    below = td-max(0,q-d)
                    assert u0<=d*H+td and u1<=d*H+below
                    assert u1<=(d-1)*q+td+d+d*(H-q)<=d*td+d*d+d*(H-q)
                    loss = sum(max(0,d-x) for x in nu[1:])
                    assert loss==d*(L-3)-sum(nu[1:])+below
                    assert below+loss==sum(abs(x-d) for x in nu[1:])
                    C["column estimates"] += 1
                    C["prefix strictly smaller"] += int(u1<sum(nu[1:]))
                    C["equality in column estimate"] += int(u1==d*H+below)
    for a in range(2,200):
        for q in range(1,3*a):
            assert q+max(2*a-2*q,0)==a+abs(a-q)
            for d in range(1,12):
                assert d*(q+max(2*a-d*q,0))>=2*a
                C["linear lower envelopes"] += 1
    for key in sorted(C):
        print(key,C[key])


if __name__=="__main__":
    main()
