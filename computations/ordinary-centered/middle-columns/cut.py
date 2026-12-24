"""Check (8) before asymptotic estimates, including moving cutoffs and padded cells."""
from collections import Counter
from itertools import combinations_with_replacement, combinations
assert __debug__


def check():
    count=Counter()
    for a in range(4,10):
        t=3
        for widths in combinations_with_replacement(range(7),a-t):
            rows=[9]*t+list(reversed(widths))
            cols=[sum(w>=i for w in rows) for i in range(1,7)]
            for n in range(a+1,a+4):
                for cutoff in (1,2,4):
                    if n<=2*cutoff:
                        continue
                    c=sum(n-u<=cutoff for u in cols)
                    last=sum(u>cutoff for u in cols)
                    assert last>=c
                    h=[u-t for u in cols[c:last]]
                    m=len(h)
                    if m>4:
                        continue
                    lam=rows+[0]*(n-a)
                    g=[u-last for u in lam[t:] if u>last]
                    v=[c-u for u in reversed(lam[t:]) if u<c]
                    old=[c-u for u in reversed(lam[t:-1]) if u<c]
                    assert old==v[int(c>0):]
                    count["row deletions"]+=bool(c)
                    count["both diagrams nonempty"]+=bool(v and g)
                    count["five or more auxiliary boxes"]+=sum(g)+sum(v)>=5
                    count["absorbed at a, retained at n"]+=any(a-u<=cutoff<n-u for u in cols)
                    for l in range(m+1):
                        j=c+l
                        ordered=sum(n-x for x in h[:l])+sum(h[l:])
                        dist=sum(abs(u-j) for u in lam[t:])
                        assert dist==sum(g)+sum(v)+ordered-t*l
                        R=a-sum(abs(u-j) for u in rows[t:])
                        assert n-ordered==R+sum(g)+sum(v)-t*l-(n-a)*(j-1)
                        count["distance identities"]+=1
                        for I in combinations(range(m),l):
                            b=sum(n-x if i in I else x for i,x in enumerate(h))
                            assert b>=ordered
                            count["subset tests"]+=1
                            count["positive odd widths"]+=j%2
                            count["strict ordering losses"]+=b>ordered
    for k,v in count.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    check()
