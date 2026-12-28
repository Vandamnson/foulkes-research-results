"""One-row Weyl extraction after transposing the last three letters."""
from itertools import permutations, combinations, product
from collections import Counter

def increments(r):
    # rho=(3,2^r). The pure site is omitted to count first occurrences.
    out=Counter()
    for seq in permutations(range(3)):
        a=tuple(q-i+j for i,(q,j) in enumerate(zip((r+1,r+1,1),seq)))
        sgn=(-1)**sum(x>y for x,y in combinations(seq,2))
        if min(a)<0:continue
        for t in range(2):
            for bc in range(a[2]-t+1):
                for ac in range(a[2]-t-bc+1):
                    for ab in range(min(a[0]-t-ac,a[1]-t-bc)+1):
                        h=(a[0]-ab-ac-t,a[1]-ab-bc-t,a[2]-ac-bc-t)
                        p=ab+ac+bc+t
                        for single in product((0,1),repeat=3):
                            if all(i<=j for i,j in zip(single,h)):
                                out[p+sum(single)]+=sgn*(-1)**(sum(h)-sum(single))
    return {k:v for k,v in out.items() if v}

if __name__=="__main__":
    for r in range(81):
        assert increments(r)=={r+3:1},(r,increments(r))
    print("3 followed by r twos, 0 <= r <= 80, one new copy at r+3")
