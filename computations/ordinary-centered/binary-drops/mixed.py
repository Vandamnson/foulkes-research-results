"""Compute all lower-bound rows and compare with the two ordinary multiplicities."""
import sys
from pathlib import Path
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-triples"))
from bounds import lower, degree, M
sys.path.insert(0,str(base/"binary-incidence"))
from two_sites import actual
from math import comb
assert __debug__


def corrections(nu,b):
    L = len(nu)+2
    ans = {}
    for v in range(1,len(nu)):
        rows = []
        for h in range(nu[v],nu[v-1]):
            rho = tuple(x-1 for x in nu[:v])+(h,)+nu[v:]
            if sum(rho)>=2*(L-1)+rho.count(1):
                rows.append((h,rho))
        if not rows:
            continue
        assert len(rows)<=3
        inc = {}
        for z,(h,rho) in enumerate(rows):
            for m in range(L,b+1):
                inc[z,m] = degree(m,rho)-degree(m-1,rho)
                assert inc[z,m]>=0
        ans[v] = (rows[0][0],rows[-1][0],inc)
    for v,(lo,hi,_) in ans.items():
        for w,(first,last,_) in ans.items():
            if w<v:
                assert last-lo<=comb(v-w+1,2)
    return ans


def check(nu,a,b):
    L,q = len(nu)+2,nu[0]
    data = corrections(nu,b)
    assert len(data)>=2
    print("L a b",L,a,b,"tail",nu)
    print("retained intervals",[(v,lo,hi) for v,(lo,hi,_) in data.items()])
    print("B S T difference bound contributions_by_shear_degree")
    n = 0
    for B in (q,b,b+1):
        assert 2*B<=L*(L-2*q)
        S,T = (actual(n0,c,(B,)+nu)[-1] for n0,c in ((a,b),(b,a)))
        terms = []
        for v,(lo,hi,inc) in data.items():
            d = lo-v
            if hi==lo:
                val = sum(num*M(a,b,m,v+1).get(B-d,0)
                          for (z,m),num in inc.items() if num)
            else:
                # For two entries the third multiplicity space is zero.
                val = lower(a,b,L,v,d,B,inc,True)[0]
            assert val>=0
            terms.append(val)
        print(B,S,T,T-S,sum(terms),terms,flush=True)
        assert sum(terms)<=T-S
        n += 1
    return n


def main():
    n = 0
    n += check((7,6,5)+(4,)*12,20,22)
    n += check((7,6,6)+(4,)*12,21,22)
    n += check((8,7,7)+(4,)*14,22,23)
    print("ordinary comparisons",n)


if __name__=="__main__":
    main()
