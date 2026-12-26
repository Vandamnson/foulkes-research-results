"""Check the degree recovery, extraction and explicit range of the injection."""
from itertools import product
from collections import Counter
from math import comb


def split():
    # Number of Y hits on old sizes 2..5 and on the new top site.
    tested=set()
    for t in product(range(6),repeat=5):
        if sum(t)!=5 or t[-1]>4: continue
        r,s,u,w,h=t
        if r!=4 or h==0: continue
        tested.add(t)
    assert tested=={(4,0,0,0,1)}
    print("extracted Y hits on old 2,3,4,5 and new 5",*tested)


def counts():
    record=Counter()
    for a in range(15,302,2):
        p=a-1
        for d in range(3):
            for e in range(7):
                if (p-d-e)%2: continue
                M=(p-d-e)//2
                L=a-M-e
                assert M>=3 and L==M+1+d and L-4==M-3+d
                assert 2*L+3*e+4*M==3*a-1-d
                assert 4+(L-4)+e+(M+1)==a+1
                assert 4+2*(L-4)+3*e+4*(M+1)==3*a-1-d
                assert (L-4)+e+M+3==p and e+2*M==p-d
                # A first part at most a-6 forces second skew exponent >=2.
                assert a-6 < (L-1)+M+max(0,e-4)
                record["symbolic" if M>=e+5 else "finite"]+=1
    print("parameter triples through a=301",sorted(record.items()))
    for v in range(1,201):
        a=8*v+9
        g=(6*v+5,)*3+(5*v+5,v+6)
        assert g[0]<=a-6 and sum(g)==3*a-1 and a>=15
    print("positive-source five-column family v=1..200")


if __name__=="__main__":
    split()
    counts()
