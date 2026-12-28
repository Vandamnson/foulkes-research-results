"""The twist-one comparison at odd gap at least three."""
import sys
from collections import Counter
sys.path[:0]=["../two-column-splitting","../odd-exterior","../common-roots"]
from binomial import binomials, difference, string_multiple
from gaussian import G, mul, diff, test
from full import ordinary
from cluster import hw


def short_width():
    cases=Counter()
    for L in range(5,258,2):
        rows=list(binomials(L))
        for x in range(1,(L-1)//2):
            v=difference(rows[x+1],rows[x-1])
            if min(v)>=0:
                cases[()]+=1
                continue
            failures=tuple(t for t in range(1,2*len(v)) if min(string_multiple(v,t))<0)
            assert set(failures)<={1,3,5}, (L,x,failures)
            cases[failures]+=1
    print("failed string lengths through L=257", sorted(cases.items()))


def small_box():
    c=0
    for L in range(5,24,2):
        for x in range(1,(L-1)//2):
            S=diff(G(x+1,L-x-1),G(x-1,L-x+1))
            for n in range(5,25):
                test(mul(G(n,L+1),S))
                c+=1
    print("small products checked directly",c)
    nu=(3,2,1)
    a,b=ordinary(5,3,nu),ordinary(5,4,nu)
    assert not hw(a) and hw(b)=={2:1,4:1}
    print("full height (3,2,1) at degrees 3 and 4",hw(a),hw(b))


if __name__=="__main__":
    small_box()
    short_width()
