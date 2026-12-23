"""Direct ordinary comparisons for interacting drops, using the degree cap."""
from pathlib import Path
from math import comb
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from two_sites import actual, degree, M
assert __debug__


def high_row(nu,a,b,B):
    # Last positive drop has no incoming higher differential.
    # Use only the t=0 piece at the smaller h, which has no incoming
    # within-row differential either. Even when there is only one h,
    # the first restriction removes no t=0 term.
    L = len(nu)+2
    v = max(i for i in range(1,len(nu)) if nu[i-1]>nu[i])
    h = nu[v]
    assert nu[v-1]-h<=2
    rho = tuple(x-1 for x in nu[:v])+(h,)+nu[v:]
    K = 5 if nu[0]>=9 else 4 if nu[0]>=6 else 3
    total = 0
    for m in range(L,b-v):
        mult = degree(m,rho)-degree(m-1,rho)
        assert mult>=0
        total += mult*M(a,b,m,v+1,K).get(B-h+v,0)
    return total


def check(nu,a,b):
    L = len(nu)+2
    q = nu[0]
    drops = [x-y for x,y in zip(nu,nu[1:]) if x>y]
    print("L a b",L,a,b,"positive drops",drops,"tail",nu)
    assert all(0<=x-y<=2 for x,y in zip(nu,nu[1:]))
    assert L<=a<b
    intervals = []
    for v in range(1,len(nu)):
        valid = []
        for h in range(nu[v],nu[v-1]):
            rho = tuple(x-1 for x in nu[:v])+(h,)+nu[v:]
            if sum(rho)>=2*(L-1)+rho.count(1):
                valid.append(h)
        if valid:
            intervals.append((v,min(valid),max(valid)))
    print("intervals",intervals)
    E = [hi-first-comb(v-w+1,2)-1
         for w,lo,hi in intervals for v,first,last in intervals if v>w]
    assert 0<=max(E)<=1
    print("largest excess",max(E))
    print("B S T difference protected_contribution")
    results = []
    for B in (q,b,b+1):
        assert 2*B<=L*(L-2*q)
        S,T = (actual(n,c,(B,)+nu)[-1] for n,c in ((a,b),(b,a)))
        val = high_row(nu,a,b,B)
        assert 0<=val<=T-S
        print(B,S,T,T-S,val,flush=True)
        results.append(val)
    return results


def main():
    vals = []
    vals += check((5,3)+(2,)*9,14,16)
    vals += check((5,4)+(2,)*9,14,16)
    vals += check((6,4)+(2,)*11,17,19)
    vals += check((7,5,3)+(2,)*12,20,22)
    vals += check((8,6,4)+(2,)*14,22,23)
    print("ordinary comparisons",len(vals),"positive protected contributions",
          sum(x>0 for x in vals))


if __name__=="__main__":
    main()
