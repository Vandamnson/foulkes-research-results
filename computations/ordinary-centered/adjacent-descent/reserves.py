"""Check the reserve inequalities in the descending inductions."""
from itertools import product


def disjoint(s,n0,nB,w):
    L = 2*s
    for m in reversed(range(s)):
        l = L+s+1
        # A full receiver can destroy one auxiliary block.
        assert l-1-s >= L >= 2*s
        hmax = n0+l*nB
        L = l+s+hmax+2*w
        assert L-l-s >= hmax+2*w
    return L


def shared(r,c,P,s,n0,nB,two):
    Lnext = Nnext = 0
    for p in range(P,-1,-1):
        t = 2*P+2-p if two else 0
        if two:
            assert t>P and t>=2
            # A mark at y contributes a new spectator.
            for j in range(1,P-p+1):
                assert t-1>=2*P+2-(p+j)>P
        if r>c:
            L = Lnext+2*s+P+3
            assert L >= 2*s
            for m in reversed(range(s)):
                l = L+s+c+1
                assert l>P and l>=2
                for hit in (0,1):
                    for damaged in range(c+1):
                        assert l-hit-damaged>=Lnext
                    assert l-hit-s>=L
                hmax = n0+l*nB+(P+t)*(r+1)
                h = n0+l*nB+p*r+t*(r-1)
                assert hmax>=h
                L = l+s+hmax
                assert L-l-s>=h
            assert L>Lnext
            Lnext = L
        else:
            u = Nnext+P+r+3
            assert u>P and u-r-1>=Nnext
            N = 3+u+(P+t)*r
            assert N >= 3+u+p*r+t*(r-1)
            assert N>Nnext
            Nnext = N
    return Lnext+Nnext


def transfers():
    # The final two steps are strict even with minimal center degrees.
    checked = 0
    for D in range(1,201):
        for h in range(D+1):
            ordinary = D-h
            receipt = h
            for donor in [D]*ordinary+[D+2,D+2]:
                assert donor>receipt
                receipt += 1
            assert receipt==D+2
            # For (3) instead, four vacancies follow the penultimate
            # transfer. There are five just before that donation.
            z = D+5-h
            assert z-(D+1-h)==4 and z-(D-h)==5
            checked += 1
    print('strict transfer schedules',checked)


def main():
    transfers()
    cases = 0
    for r in range(1,9):
        largest = 0
        for P,s,(n0,nB) in product(range(0,10),range(1,5),[(7,2),(20,9),(53,60)]):
            w = 5*(3*(r+2)+3*r*(r+1)//2)
            largest = max(largest,disjoint(s,n0,nB,w))
            for c in range(1,r+1):
                v = shared(r,c,P,s,n0,nB,c==1)
                largest = max(largest,v)
                cases += 1
        print('rank',r,'largest count in sample has',len(str(largest)),'digits')
    print('shared recursions',cases)


main()
