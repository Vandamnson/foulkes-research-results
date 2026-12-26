"""Identify pure commuting variables before and after a tight shift."""
from math import comb
from itertools import combinations


def check(k,j,f,s):
    parity = (j+1)%2
    terms = []
    for i in range(parity,k+1,2):
        d = comb(f+s+i-1,f-1)
        for B in combinations(range(k),i):
            Z = set(range(j))-set(B)
            U = set(B)-set(range(j))
            c = len(Z)+len(U)-1
            assert s+j+len(U)-len(Z)==s+i
            assert c>=0 and c%2==0
            if j==1:
                assert c==i-2*int(0 in B)
            if j==0:
                assert c==i-1
            terms.append((c,d))
    R = sum(d for c,d in terms if c==0)
    assert R==j*comb(f+s+j-2,f-1)+(k-j)*comb(f+s+j,f-1)
    costs = [c for c,d in terms if c]
    if not costs:
        assert k<=2
        return
    i = costs.index(2)
    for phi in [0,2,6,34,1000,2*10**8]:
        n = [phi//(2*len(costs)*c) for c in costs]
        left = phi-sum(x*c for x,c in zip(n,costs))
        assert left>=0 and left%2==0
        n[i] += left//2
        assert sum(x*c for x,c in zip(n,costs))==phi
        if phi>=4*len(costs)*max(costs):
            assert 4*len(costs)*max(costs)*min(n)>=phi


if __name__ == "__main__":
    count = 0
    for f,s in ((9,6),(16,17),(50,46)):
        for k in range(2,11):
            for j in range(k+1):
                check(k,j,f,s)
                count += 1
    print("shifts",count,"all subsets through 10 letters")
    print("degree, cost parity, neighbor dimensions and slack allocation verified")
